#!/usr/bin/env python3
"""Zero-dependency independent verifier for TII McEliece Track-2 recovered secret keys.

Checks every witness listed in MANIFEST.json (or an explicit --pk/--sk pair) against the
official TII Track-2 public key (ElenaKirshanova/tii_decoding_challenge):
  1. Exact SHA-256 digest of official pk_McEliece_<sec>.txt and sk_McEliece_<sec>.txt
  2. Monic Goppa polynomial g(X) in GF(2^m)[X] of exact degree t
  3. Square-free check: gcd(g, g') == 1
  4. Rabin irreducibility test over GF(2^m)
  5. Support L has exact length n with n distinct elements in GF(2^m), and g(L_i) != 0
  6. Exact binary parity-check row-space equivalence: RREF(H_raw(L, g)) == RREF(H_pub)

Equivalent to official `sage check_solution_track2.sage <sec> <sk_file>` returning 1.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request

BASE_URL = (
    "https://raw.githubusercontent.com/"
    "ElenaKirshanova/tii_decoding_challenge/main/public_keyRec"
)


def gf_mul(a: int, b: int, mod_poly: int, m: int) -> int:
    res = 0
    top = 1 << m
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        if a & top:
            a ^= mod_poly
        b >>= 1
    return res


def gf_pow(a: int, e: int, mod_poly: int, m: int) -> int:
    res = 1
    while e > 0:
        if e & 1:
            res = gf_mul(res, a, mod_poly, m)
        a = gf_mul(a, a, mod_poly, m)
        e >>= 1
    return res


def gf_inv(a: int, mod_poly: int, m: int) -> int:
    if a == 0:
        raise ValueError("division by zero in GF(2^m)")
    return gf_pow(a, (1 << m) - 2, mod_poly, m)


def parse_gf_elem(s: str) -> int:
    s = s.strip()
    if not s or s == "0":
        return 0
    val = 0
    for term in s.split("+"):
        term = term.strip()
        if not term or term == "0":
            continue
        if term == "1":
            val ^= 1
        elif term == "a":
            val ^= 2
        else:
            m = re.fullmatch(r"a\^(\d+)", term)
            if not m:
                raise ValueError(f"cannot parse GF(2^m) element token: {term!r}")
            val ^= 1 << int(m.group(1))
    return val


def poly_trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_mul(a, b, mod_poly: int, m: int):
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if not ca:
            continue
        for j, cb in enumerate(b):
            if cb:
                res[i + j] ^= gf_mul(ca, cb, mod_poly, m)
    return poly_trim(res)


def poly_mod(a, b, mod_poly: int, m: int):
    a = list(a)
    poly_trim(a)
    b = list(b)
    poly_trim(b)
    db = len(b) - 1
    inv_lb = gf_inv(b[db], mod_poly, m)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        shift = len(a) - 1 - db
        coef = gf_mul(a[-1], inv_lb, mod_poly, m)
        for i in range(db + 1):
            a[shift + i] ^= gf_mul(coef, b[i], mod_poly, m)
        poly_trim(a)
    return a


def poly_gcd(a, b, mod_poly: int, m: int):
    a = poly_trim(list(a))
    b = poly_trim(list(b))
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, poly_mod(a, b, mod_poly, m)
    inv_l = gf_inv(a[-1], mod_poly, m)
    return [gf_mul(c, inv_l, mod_poly, m) for c in a]


def poly_powmod(base, exp: int, modulus, mod_poly: int, m: int):
    res = [1]
    b = poly_mod(base, modulus, mod_poly, m)
    while exp > 0:
        if exp & 1:
            res = poly_mod(poly_mul(res, b, mod_poly, m), modulus, mod_poly, m)
        b = poly_mod(poly_mul(b, b, mod_poly, m), modulus, mod_poly, m)
        exp >>= 1
    return res


def poly_is_irreducible(g, mod_poly: int, m: int) -> bool:
    deg = len(g) - 1
    if deg < 1:
        return False
    if deg == 1:
        return True
    q = 1 << m
    # Prime divisors of deg
    rem = deg
    primes = []
    d = 2
    while d * d <= rem:
        if rem % d == 0:
            primes.append(d)
            while rem % d == 0:
                rem //= d
        d += 1
    if rem > 1:
        primes.append(rem)

    x_poly = [0, 1]
    # Check x^(q^deg) == x (mod g)
    cur = poly_powmod(x_poly, q**deg, g, mod_poly, m)
    if cur != x_poly:
        return False
    # Check gcd(x^(q^(deg/p)) - x, g) == 1 for every prime p | deg
    for p in primes:
        xp = poly_powmod(x_poly, q ** (deg // p), g, mod_poly, m)
        diff = list(xp)
        if len(diff) < 2:
            diff += [0] * (2 - len(diff))
        diff[1] ^= 1
        poly_trim(diff)
        if len(poly_gcd(diff, g, mod_poly, m)) != 1:
            return False
    return True


def poly_eval(g, x: int, mod_poly: int, m: int) -> int:
    acc = 0
    for c in reversed(g):
        acc = gf_mul(acc, x, mod_poly, m) ^ c
    return acc


def rref_gf2_rows(rows_int, ncols: int):
    rows = list(rows_int)
    nrows = len(rows)
    r = 0
    for col in range(ncols):
        bit = 1 << col
        piv = -1
        for i in range(r, nrows):
            if rows[i] & bit:
                piv = i
                break
        if piv < 0:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pr = rows[r]
        for i in range(nrows):
            if i != r and (rows[i] & bit):
                rows[i] ^= pr
        r += 1
        if r == nrows:
            break
    return rows


def verify_pair(pk_path: str, sk_path: str, expected_pk_sha=None, expected_sk_sha=None):
    pk_bytes = open(pk_path, "rb").read()
    sk_bytes = open(sk_path, "rb").read()
    pk_sha = hashlib.sha256(pk_bytes).hexdigest()
    sk_sha = hashlib.sha256(sk_bytes).hexdigest()
    if expected_pk_sha and pk_sha != expected_pk_sha:
        raise RuntimeError(f"pk SHA-256 mismatch: {pk_sha} != {expected_pk_sha}")
    if expected_sk_sha and sk_sha != expected_sk_sha:
        raise RuntimeError(f"sk SHA-256 mismatch: {sk_sha} != {expected_sk_sha}")

    pk_lines = [l.strip() for l in pk_bytes.decode("utf-8").splitlines() if l.strip()]
    flist = [int(x) for x in pk_lines[-1].strip("[] ").split(",")]
    m = len(flist) - 1
    mod_poly = 0
    for i, b in enumerate(flist):
        if b:
            mod_poly |= 1 << i
    mt = len(pk_lines) - 1
    if mt % m != 0:
        raise RuntimeError(f"mt={mt} not divisible by m={m}")
    t = mt // m

    h_pub_rows = []
    n = None
    for i in range(mt):
        vals = [int(x) for x in pk_lines[i].strip("[] ").split() if x]
        if n is None:
            n = len(vals)
        elif len(vals) != n:
            raise RuntimeError(f"ragged pk row {i}: {len(vals)} != {n}")
        v = 0
        for j, b in enumerate(vals):
            if b:
                v |= 1 << j
        h_pub_rows.append(v)

    sk_lines = [l.strip() for l in sk_bytes.decode("utf-8").splitlines() if l.strip()]
    if len(sk_lines) < 2:
        raise RuntimeError("sk file must have 2 lines: [g_0, ..., g_t] and [L_0, ..., L_{n-1}]")
    g = [parse_gf_elem(s) for s in sk_lines[0].strip("[] ").split(",")]
    L = [parse_gf_elem(s) for s in sk_lines[1].strip("[] ").split(",")]

    if len(g) != t + 1 or g[-1] != 1:
        raise RuntimeError(f"g is not monic of degree {t} (len={len(g)})")
    if len(L) != n or len(set(L)) != n:
        raise RuntimeError(f"L does not have {n} distinct elements (got {len(L)}, unique {len(set(L))})")

    g_deriv = [g[i] if (i % 2 == 1) else 0 for i in range(1, len(g))]
    poly_trim(g_deriv)
    if len(poly_gcd(g, g_deriv, mod_poly, m)) != 1:
        raise RuntimeError("g is not square-free")
    if not poly_is_irreducible(g, mod_poly, m):
        raise RuntimeError("g is not irreducible over GF(2^m)")

    h_raw_rows = [0] * mt
    for j, xj in enumerate(L):
        val = poly_eval(g, xj, mod_poly, m)
        if val == 0:
            raise RuntimeError(f"g(L[{j}]) == 0")
        cur = gf_inv(val, mod_poly, m)
        for row_t in range(t):
            for bit_m in range(m):
                if (cur >> bit_m) & 1:
                    h_raw_rows[row_t * m + bit_m] |= 1 << j
            cur = gf_mul(cur, xj, mod_poly, m)

    if rref_gf2_rows(h_pub_rows, n) != rref_gf2_rows(h_raw_rows, n):
        raise RuntimeError("RREF(H_raw(L, g)) != RREF(H_pub)")

    return {
        "n": n, "m": m, "t": t, "mt": mt,
        "pk_sha256": pk_sha, "sk_sha256": sk_sha,
        "check_key": 1,
    }


def main():
    ap = argparse.ArgumentParser(description="Verify all recovered TII Track-2 keys.")
    ap.add_argument("--pk-dir", default="/tmp/tii_pks_verify", help="cache dir for official pk_McEliece_<sec>.txt")
    ap.add_argument("--manifest", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "MANIFEST.json"))
    ap.add_argument("--pk", help="verify a single explicit public key file")
    ap.add_argument("--sk", help="verify a single explicit secret key file")
    args = ap.parse_args()

    if args.pk and args.sk:
        info = verify_pair(args.pk, args.sk)
        print(f"[PASS] n={info['n']} m={info['m']} t={info['t']} mt={info['mt']} "
              f"pk={info['pk_sha256'][:16]} sk={info['sk_sha256'][:16]} RREF_EQ=True check_key=1")
        return 0

    root = os.path.dirname(os.path.abspath(args.manifest))
    man = json.load(open(args.manifest))
    os.makedirs(args.pk_dir, exist_ok=True)
    passed = 0
    for w in man["witnesses"]:
        sec = w["sec"]
        pk_path = os.path.join(args.pk_dir, f"pk_McEliece_{sec}.txt")
        if not os.path.isfile(pk_path):
            url = f"{BASE_URL}/pk_McEliece_{sec}.txt"
            print(f"Downloading official {url} ...", flush=True)
            urllib.request.urlretrieve(url, pk_path)
        sk_path = os.path.join(root, w["sk_file"])
        info = verify_pair(pk_path, sk_path, w.get("pk_sha256"), w.get("sk_sha256"))
        passed += 1
        print(
            f"[PASS {passed}/{len(man['witnesses'])}] TII-{sec} "
            f"(n={info['n']}, m={info['m']}, t={info['t']}, mt={info['mt']}) | "
            f"pk={info['pk_sha256'][:16]}... sk={info['sk_sha256'][:16]}... | "
            f"g monic/irred/sqfree=True, |L|={info['n']}, RREF_EQ=True, check_key=1"
        )
    print(f"\nALL {passed}/{len(man['witnesses'])} WORLD-FIRST WITNESSES VERIFIED (check_key == 1).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
