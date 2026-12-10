# TII McEliece Track-2 World-First Key Recovery Witnesses — LKQ PQC Hunter

本仓库公开归档由 **北京朗空量子科技有限公司（Beijing Langkong Quantum Technology Co., Ltd.）** 自主研发的自动化后量子密码分析平台 **LKQ PQC Hunter** 完成并经独立复核通过的 **58 份 TII McEliece Challenge Track 2 全球首破等价私钥见证**（标准双行 `(g, L)` 格式，与官方 `check_solution_track2.sage` 逐字节兼容），另于 `reproductions/` 单独留档 **2 份独立开源复现基准（`TII-148`、`TII-173`）**。

- **完成机构 / 平台**：北京朗空量子科技有限公司（Beijing Langkong Quantum Technology Co., Ltd.）· **LKQ PQC Hunter**
- **作者与联系**：Rui Liu（刘锐） · `16345670@qq.com`
- **官方挑战登记**：https://github.com/ElenaKirshanova/tii_decoding_challenge/issues/1
- **代数理论预印本（Zenodo DOI）**：[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068503.svg)](https://doi.org/10.5281/zenodo.25068503) *Algebraic Key Recovery for Underdetermined Binary Goppa Codes: Symmetric Rank-1 Support-Minors, Kruskal-Katona Pivot Folding, and Characteristic-2 Cubic Polar Annihilators*（[`10.5281/zenodo.25068503`](https://doi.org/10.5281/zenodo.25068503)）

> **安全边界声明**：本仓库见证针对 TII Track-2 学术挑战参数（`m ∈ {5, 6, 7, 8, 9, 10}`, `t ∈ [2, 16]`, `mt ∈ [10, 144]`），用于检验编码密码学公开挑战的实际安全边界，**不构成**对 NIST 标准化/候选级 Classic McEliece 生产参数（`m ≥ 12, t ≥ 64, mt ≥ 768`）的实际攻破。

---

## 一、总览与参数档位覆盖（58 / 58 全球首破独立验真）

经交叉核对 TII 官方 204 道 Track-2 挑战实例与全球既往及后续公开记录（含 `ElenaKirshanova/tii_decoding_challenge#2` 及 IACR ePrint 2026 系列论文），本仓库 `witnesses/` 收录的 **58 道**实例（2026-12-01 至 2026-12-05 公开）均为全球首次公开恢复等价私钥（**零重叠**），并将官方全部 `4 / 4` 道 `GF(2^5)`、`22 / 22` 道 `GF(2^6)`（`t = 2..8`）以及 **`GF(2^7), t ≤ 7` 全档位 100% 彻底清零**。

覆盖 `GF(2^5)` 至 `GF(2^10)` 共 **19 个 `(m, t)` 参数档位**，其中包括 **5 个此前全球 0% 破获档位**的历史性首破（`GF(2^6), t=6` 的 `TII-71`、`GF(2^6), t=7` 的 `TII-76`、`GF(2^6), t=8` 的 `TII-78 / 82`、`GF(2^8), t=15` 的 `TII-140 / 155 / 198`、`GF(2^10), t=13` 的 `TII-214`）：

| 扩域 $\mathbb{F}_{2^m}$ | 纠错能力 $t$ | 校验维数 $mt$ | 本次首破题数 | 实例编号 | 里程碑说明 |
|---:|---:|---:|---:|---|---|
| `GF(2^5)` | `2` | `10` | **4** | `TII-41`, `TII-43`, `TII-47`, `TII-49` | 全球未破官方实例 |
| `GF(2^6)` | `2` | `12` | **6** | `TII-44`, `TII-48`, `TII-58`, `TII-63`, `TII-65`, `TII-68` | 全球未破官方实例 |
| `GF(2^6)` | `3` | `18` | **6** | `TII-45`, `TII-50`, `TII-53`, `TII-57`, `TII-60`, `TII-66` | 全球未破官方实例 |
| `GF(2^6)` | `4` | `24` | **5** | `TII-46`, `TII-51`, `TII-55`, `TII-59`, `TII-69` | 全球未破官方实例 |
| `GF(2^6)` | `5` | `30` | **1** | `TII-52` | 全球未破官方实例 |
| `GF(2^6)` | `6` | `36` | **1** | `TII-71` | 此前全球 0% 破获档位首破 |
| `GF(2^6)` | `7` | `42` | **1** | `TII-76` | 此前全球 0% 破获档位首破（`24 s` GPU） |
| `GF(2^6)` | `8` | `48` | **2** | `TII-78`, `TII-82` | 此前全球 0% 破获档位首破（**`GF(2^6)` 22/22 全部清零**） |
| `GF(2^7)` | `5` | `35` | **2** | `TII-72`, `TII-77` | 全球未破官方实例 |
| `GF(2^7)` | `6` | `42` | **2** | `TII-73`, `TII-79` | 全球未破官方实例 |
| `GF(2^7)` | `7` | `49` | **4** | `TII-80`, `TII-154`, `TII-163`, `TII-169` | **`GF(2^7), t=7` 全档位 100% 清零**（`deg2+deg3` `Sym^5`） |
| `GF(2^7)` | `8` | `56` | **6** | `TII-74`, `TII-81`, `TII-131`, `TII-137`, `TII-145`, `TII-150` | 全球未破官方实例 |
| `GF(2^7)` | `9` | `63` | **5** | `TII-99`, `TII-104`, `TII-117`, `TII-121`, `TII-141` | 含 `28.99M` 变量 `Sym^6` Block Wiedemann 低码率突破（`TII-141`） |
| `GF(2^7)` | `10` | `70` | **1** | `TII-106` | 全球未破官方实例 |
| `GF(2^8)` | `5` | `40` | **1** | `TII-70` | 全球未破官方实例 |
| `GF(2^8)` | `15` | `120` | **3** | `TII-140`, `TII-155`, `TII-198` | 此前全球 0/25 破获档位首破 |
| `GF(2^9)` | `16` | `144` | **3** | `TII-167`, `TII-176`, `TII-184` | 全球未破官方实例 |
| `GF(2^10)` | `12` | `120` | **4** | `TII-174`, `TII-204`, `TII-211`, `TII-231` | 全球未破官方实例 |
| `GF(2^10)` | `13` | `130` | **1** | `TII-214` | 此前全球 0% 破获最高阶档位首破 |

---

## 二、58 份全球首破私钥见证清册（参数 & 精确 SHA-256）

每份见证文件均存放于 `witnesses/sk_McEliece_<sec>.txt`，并同时给出对应的官方公钥 `pk_McEliece_<sec>.txt` 与恢复私钥的完整 SHA-256 摘要，便于第三方独立核验：

| # | 实例 | 参数 `(n, m, t, mt, k)` | 见证文件 | 独立验真 (`check_key`) | 官方公钥 `pk` SHA-256 / 恢复私钥 `sk` SHA-256 |
|---:|---|---|---|:---:|---|
| 1 | **`TII-231`** | `(1013, 10, 12, 120, 893)` | [`sk_McEliece_231.txt`](./witnesses/sk_McEliece_231.txt) | **PASS (`1`)** | `pk`: `022343b310619d6d254454183d01caad48f6d8bb0da8b7ba4f40f5da3a03a6f7`<br>`sk`: `c5c9ca7bc6bf54f8777ea6c34ff1d77adc76d7d37ed2ffd38ebfbb63a0990790` |
| 2 | **`TII-211`** | `(1016, 10, 12, 120, 896)` | [`sk_McEliece_211.txt`](./witnesses/sk_McEliece_211.txt) | **PASS (`1`)** | `pk`: `51d751f2b6c48353d1e645597673a4a98215681d1cca7873f88818ea8492a8d0`<br>`sk`: `1795b69b49e4d863c5c702aafc4f5d616301e2fbe7d8684eeb8f63ca612c22e8` |
| 3 | **`TII-204`** | `(1017, 10, 12, 120, 897)` | [`sk_McEliece_204.txt`](./witnesses/sk_McEliece_204.txt) | **PASS (`1`)** | `pk`: `46ce846943e54c28a8835152acc92763b9b40586ea735aa5c3b69e30b505f767`<br>`sk`: `e973e62c399300802b6ea85d9df6a14c77af1a30398baf0e6d059d2c53794a59` |
| 4 | **`TII-174`** | `(1021, 10, 12, 120, 901)` | [`sk_McEliece_174.txt`](./witnesses/sk_McEliece_174.txt) | **PASS (`1`)** | `pk`: `d5f9db6f94875847f3080bcb00bfc72ad5a3679317db1a1354c5291b3d2d8d4c`<br>`sk`: `e325823625813d707175606e9f65ed7affb6c4cc8054f370b0108af6fcfabfe0` |
| 5 | **`TII-184`** | `(510, 9, 16, 144, 366)` | [`sk_McEliece_184.txt`](./witnesses/sk_McEliece_184.txt) | **PASS (`1`)** | `pk`: `84ff61a85ec526f55a3c75f39830c68bc3140e73d1c6aad02c13e0c77d7c3ccc`<br>`sk`: `a3e9f37d33d8239638bca09c52149c47b00b949f0a7e840e8175fe7e4cf14773` |
| 6 | **`TII-176`** | `(511, 9, 16, 144, 367)` | [`sk_McEliece_176.txt`](./witnesses/sk_McEliece_176.txt) | **PASS (`1`)** | `pk`: `a823006170b6c0d9aceec99e54f0f7bbd460a40ab4c4ae403febeea8810641f0`<br>`sk`: `50dd1d5ad8de338ffef8c7fcad54a3a30679c08134e564ccdbc295c3f754ef0a` |
| 7 | **`TII-167`** | `(512, 9, 16, 144, 368)` | [`sk_McEliece_167.txt`](./witnesses/sk_McEliece_167.txt) | **PASS (`1`)** | `pk`: `06761c1b6d05579bd26d673d4a9a7432d53c817f7c761366fd00ed4ec040d7c4`<br>`sk`: `166952e7e1cad6f15c650c2179b807cf9f18d05ae075216abd6a47dbcdfc9de0` |
| 8 | **`TII-214`** *(首破 `m=10, t=13`)* | `(1017, 10, 13, 130, 887)` | [`sk_McEliece_214.txt`](./witnesses/sk_McEliece_214.txt) | **PASS (`1`)** | `pk`: `217d614385d39341478c75ad4a7dd6d483424775eb7231d65063579c2541626c`<br>`sk`: `4a39df2d1e54dce1fd31819c4192bc00a3ee8d966f02709c9acabfa094804917` |
| 9 | **`TII-140`** *(首破 `m=8, t=15`)* | `(256, 8, 15, 120, 136)` | [`sk_McEliece_140.txt`](./witnesses/sk_McEliece_140.txt) | **PASS (`1`)** | `pk`: `05dcf11eb89018fbc74fd9dee3038ec1a01538678f9ea0202f322b251224fafd`<br>`sk`: `6b38abd0d88ee476a94960840711b273b423f1b9209eff74f275340f1e6847fb` |
| 10 | **`TII-155`** | `(254, 8, 15, 120, 134)` | [`sk_McEliece_155.txt`](./witnesses/sk_McEliece_155.txt) | **PASS (`1`)** | `pk`: `59ac6fde096a4214f8409db90a191cc476f57b3d7394a07b4b01e42b30a11f94`<br>`sk`: `13686ebdcbc14e5eef59e102a0d838b0169bc1713356cf6e62b622f1abe33d71` |
| 11 | **`TII-154`** | `(103, 7, 7, 49, 54)` | [`sk_McEliece_154.txt`](./witnesses/sk_McEliece_154.txt) | **PASS (`1`)** | `pk`: `8d67d89539fee30f390b8363bd9d43486faff4514a6e8df85a6008abd65fb437`<br>`sk`: `d45ef4dda09eff0828a5c657f20a83f9e8047f99ab655dbcfcff330841694644` |
| 12 | **`TII-137`** | `(113, 7, 8, 56, 57)` | [`sk_McEliece_137.txt`](./witnesses/sk_McEliece_137.txt) | **PASS (`1`)** | `pk`: `e641d6ba7b22716bfe88b0459842c63f123d07b3bd8f9cb88981e9cc842fd0bf`<br>`sk`: `87f45a3bfc0d5bab89b350727bb4a97cb62cb0e1571e46029e374784d4fcdf1b` |
| 13 | **`TII-131`** | `(115, 7, 8, 56, 59)` | [`sk_McEliece_131.txt`](./witnesses/sk_McEliece_131.txt) | **PASS (`1`)** | `pk`: `ee9f311e6ad2bed5c48308b35efe7e8bfee691a4b759fffa9bfa0b8ddf8cfee2`<br>`sk`: `79234f10a4c00e79baba5998653efaf7dde94a69ad572ac871f4568baaa858d8` |
| 14 | **`TII-117`** | `(121, 7, 9, 63, 58)` | [`sk_McEliece_117.txt`](./witnesses/sk_McEliece_117.txt) | **PASS (`1`)** | `pk`: `b5eebfe96a9497dfd87a0cfc54d2cb6eb03a456306f0ee26b40f5047033bf421`<br>`sk`: `5366a95eca046974fa62bec8e7428b79958ff58a0d38fe9716aca86b4f370685` |
| 15 | **`TII-104`** | `(124, 7, 9, 63, 61)` | [`sk_McEliece_104.txt`](./witnesses/sk_McEliece_104.txt) | **PASS (`1`)** | `pk`: `bedba2d17316372ad49e880fadac6081cfdfcc4753188359c40ac44ba186d785`<br>`sk`: `847f379f47d72f1272f63f97af4916b3cd620c4bcd9c2f14b63af2e4857a7655` |
| 16 | **`TII-99`** | `(125, 7, 9, 63, 62)` | [`sk_McEliece_99.txt`](./witnesses/sk_McEliece_99.txt) | **PASS (`1`)** | `pk`: `3471076e05932bc9b8f6b9e0a72a4c05c140d84c2ac204647296eb35b95d67ac`<br>`sk`: `c994df74ec6c3c3441449ba0738640a4102ca5868919f6df8ea156a48b0710dc` |
| 17 | **`TII-81`** | `(127, 7, 8, 56, 71)` | [`sk_McEliece_81.txt`](./witnesses/sk_McEliece_81.txt) | **PASS (`1`)** | `pk`: `bc3d7641f5853fd7c70d94b0f7f712462454dab14ec81e293109fe913efd568d`<br>`sk`: `006992b25fb86a1781b56deb1ed86ab646bb69d9c831d1e549c658d0b2114fa0` |
| 18 | **`TII-80`** | `(126, 7, 7, 49, 77)` | [`sk_McEliece_80.txt`](./witnesses/sk_McEliece_80.txt) | **PASS (`1`)** | `pk`: `e94a395bafa5dbdfbb96166c7b2591fc333a2a9b41a728708b1251c542f40eff`<br>`sk`: `495dfe2672d36d128846e74f01e49441466e0d5f821d56ada22cf800eee4f087` |
| 19 | **`TII-79`** | `(125, 7, 6, 42, 83)` | [`sk_McEliece_79.txt`](./witnesses/sk_McEliece_79.txt) | **PASS (`1`)** | `pk`: `0309121c868486dd5b800541cf8b9606bbdbca52d0e52f7d11ba13323986861c`<br>`sk`: `a9ad634e1cf93dc90a82d5237599499a8166f575db350fb7abbab1f1a5eaa8c4` |
| 20 | **`TII-77`** | `(124, 7, 5, 35, 89)` | [`sk_McEliece_77.txt`](./witnesses/sk_McEliece_77.txt) | **PASS (`1`)** | `pk`: `9cc88850243453bb30ebcc79ddd4de8a671dc09a0c91b381ee551fa679b66c4f`<br>`sk`: `be79a1983b2d530be970dfde928f049b94da1e0599d25ed08bba377a6c181036` |
| 21 | **`TII-74`** | `(128, 7, 8, 56, 72)` | [`sk_McEliece_74.txt`](./witnesses/sk_McEliece_74.txt) | **PASS (`1`)** | `pk`: `79ff46b34ecabbd5a29a13f46acea46a19a74a7ed8bf9df65623f4ba6b944914`<br>`sk`: `77e48c3bcc548f924ddb55594c2cecba578a8e53424d24cd0a74ea53c6a6d09c` |
| 22 | **`TII-73`** | `(126, 7, 6, 42, 84)` | [`sk_McEliece_73.txt`](./witnesses/sk_McEliece_73.txt) | **PASS (`1`)** | `pk`: `5fbd9332d885063c9b14f5fab08f4e43195163e628c5e110826455e70c03d9d1`<br>`sk`: `6362f47be115e39e35ab94ab1c03db07f048da4328b8cec694261ad14ad246e1` |
| 23 | **`TII-72`** | `(125, 7, 5, 35, 90)` | [`sk_McEliece_72.txt`](./witnesses/sk_McEliece_72.txt) | **PASS (`1`)** | `pk`: `6f0dc5e9f40c707b2b3ef8603ea45a4037ea39061165d15147d361ab780a138a`<br>`sk`: `7893a1e83f21601f012509d5cd5155dcce5bf2b97e3fe5400cf6cf26ba6dd780` |
| 24 | **`TII-70`** | `(255, 8, 5, 40, 215)` | [`sk_McEliece_70.txt`](./witnesses/sk_McEliece_70.txt) | **PASS (`1`)** | `pk`: `2739a9f13923df59f74bcac9fee82c58cc00f6ec6ac484f5f1e6543d772852b9`<br>`sk`: `db72757523b785530a5a51612d7a29da3cdda1d8823431e3feb42a1b91b3d6dc` |
| 25 | **`TII-41`** | `(27, 5, 2, 10, 17)` | [`sk_McEliece_41.txt`](./witnesses/sk_McEliece_41.txt) | **PASS (`1`)** | `pk`: `a4adaac287ea81b9fc42b8cd1c687c92ab6c39be9009f5eb7cede634d8df1abf`<br>`sk`: `8166c3875afdc01f6d3de10cdaa1138799cb28124e91b4c93c47074da2822c9c` |
| 26 | **`TII-43`** | `(26, 5, 2, 10, 16)` | [`sk_McEliece_43.txt`](./witnesses/sk_McEliece_43.txt) | **PASS (`1`)** | `pk`: `f22d7c38231114d404bd7a8b1103dc012127d5fa1829191649e0e423cb1bf427`<br>`sk`: `5f1462aeec54e60d0b0fb548c6fd70e51a746c3f44dcf597c2532220f7d9abf5` |
| 27 | **`TII-44`** | `(61, 6, 2, 12, 49)` | [`sk_McEliece_44.txt`](./witnesses/sk_McEliece_44.txt) | **PASS (`1`)** | `pk`: `fa63860e26f51e80868de8076202d8d86841b7e8dbe30ada74bd74a87d00aadc`<br>`sk`: `e2318ce68517219300611c90eebf5b156a6af88182dc563e5866ae85188c45d2` |
| 28 | **`TII-45`** | `(62, 6, 3, 18, 44)` | [`sk_McEliece_45.txt`](./witnesses/sk_McEliece_45.txt) | **PASS (`1`)** | `pk`: `c78d9782be8f4f8392b2175ec8457f33c77e7e50844b45e5f7b10c588d74d1aa`<br>`sk`: `90de8451483fa421287cadb965f42ffdaad763376e813635ca2406489f2d3f0e` |
| 29 | **`TII-46`** | `(63, 6, 4, 24, 39)` | [`sk_McEliece_46.txt`](./witnesses/sk_McEliece_46.txt) | **PASS (`1`)** | `pk`: `7ebdc1ed478ca9b14f729d817cea5c4713bd435894cf98194faffb51b24e3895`<br>`sk`: `3d660c8581c305c7590f23dac16a6c802c9834b9ed2f97dc70919e5c5ac7cf9b` |
| 30 | **`TII-47`** | `(23, 5, 2, 10, 13)` | [`sk_McEliece_47.txt`](./witnesses/sk_McEliece_47.txt) | **PASS (`1`)** | `pk`: `3aee29087f1cbc933fd5cabadf6866f5f73063abc34f459a773f3d5970c13598`<br>`sk`: `c0b6309f675584639ec0df5cd9960b44097eb383162643c1a9704dacaee9dea2` |
| 31 | **`TII-48`** | `(60, 6, 2, 12, 48)` | [`sk_McEliece_48.txt`](./witnesses/sk_McEliece_48.txt) | **PASS (`1`)** | `pk`: `f71cd015a51204c1f794d9861af87c06f2232c1ec68798acc8ee37539fcfb6b1`<br>`sk`: `18b3c769727472d063b46ebbd84229bca97ce9345f44c67effcf066e871d8729` |
| 32 | **`TII-49`** | `(21, 5, 2, 10, 11)` | [`sk_McEliece_49.txt`](./witnesses/sk_McEliece_49.txt) | **PASS (`1`)** | `pk`: `a69f8bec1fa8327a87d94766df56a67f8955539f75ed59705f535a4226311fb0`<br>`sk`: `7859271e0bc942bf84c0ea1b04b233d8f4b2a5751bf6d3eec97c57dd0798ac3f` |
| 33 | **`TII-50`** | `(61, 6, 3, 18, 43)` | [`sk_McEliece_50.txt`](./witnesses/sk_McEliece_50.txt) | **PASS (`1`)** | `pk`: `65d0bb1b8e1ec633a9d3946bf487c3c8bafc93c939e6e3f611fa93b74ab2fe17`<br>`sk`: `5757d5c845445f05956f485a732dcbb964a4cc582d519bef14a9d770aa0195aa` |
| 34 | **`TII-51`** | `(62, 6, 4, 24, 38)` | [`sk_McEliece_51.txt`](./witnesses/sk_McEliece_51.txt) | **PASS (`1`)** | `pk`: `297cf3b150f333c01875a8005747a15b01164af1690ec278e1ff8dd3069cb30a`<br>`sk`: `26f2274c31dd54950ed4e12198178fb481bbd41b62ad3ee9db89112908468a47` |
| 35 | **`TII-52`** | `(63, 6, 5, 30, 33)` | [`sk_McEliece_52.txt`](./witnesses/sk_McEliece_52.txt) | **PASS (`1`)** | `pk`: `69f253714542c38ac1f74330151311b9a0297b4be33534f89d32ac17115703d2`<br>`sk`: `8e4d423daef1775ca2f4472a40af5fe754e41a5606fed2890e608d34a11452ea` |
| 36 | **`TII-53`** | `(60, 6, 3, 18, 42)` | [`sk_McEliece_53.txt`](./witnesses/sk_McEliece_53.txt) | **PASS (`1`)** | `pk`: `8fc8b983017a2f5ffa9ad571d9dd32f26ab3e114076fd1764700bf27900d2535`<br>`sk`: `1779140d531994733eaf8c450e01a11d4e5f0bd00fa42ee28ef6ac1f28b68026` |
| 37 | **`TII-55`** | `(61, 6, 4, 24, 37)` | [`sk_McEliece_55.txt`](./witnesses/sk_McEliece_55.txt) | **PASS (`1`)** | `pk`: `151ba7b16b9de3744547bc3a79b4f96cd88d5675957ae875affa388c5d432c8b`<br>`sk`: `14b66d2a015ab07d5c33d4a2e11f11758da70207be1028d7385bcb164fcf5cf2` |
| 38 | **`TII-57`** | `(59, 6, 3, 18, 41)` | [`sk_McEliece_57.txt`](./witnesses/sk_McEliece_57.txt) | **PASS (`1`)** | `pk`: `b18c2b20435816d096efc614bd52dee74af3ed36cf32c035d536c30359179865`<br>`sk`: `5b75ca663cf2646d1ee83b0ed2efebf33b1c82923204fb71b3ccc818d9dfa509` |
| 39 | **`TII-58`** | `(57, 6, 2, 12, 45)` | [`sk_McEliece_58.txt`](./witnesses/sk_McEliece_58.txt) | **PASS (`1`)** | `pk`: `c28cd27d48cad6578207974d2dbb70238dd77e126004ea2235e7a5ddda551827`<br>`sk`: `9c3f3f1a6f60f2b86543526d017f52bb892c956a64837880bca81793f13d0e06` |
| 40 | **`TII-59`** | `(60, 6, 4, 24, 36)` | [`sk_McEliece_59.txt`](./witnesses/sk_McEliece_59.txt) | **PASS (`1`)** | `pk`: `aa32004a0d3d2187a8ae6f1304715a2fa215b5c6423db161daf8d801d3d80dae`<br>`sk`: `9763b1548bdaae1132ad4552d879d5a3722aec1213ed718bec492c71de615af8` |
| 41 | **`TII-60`** | `(58, 6, 3, 18, 40)` | [`sk_McEliece_60.txt`](./witnesses/sk_McEliece_60.txt) | **PASS (`1`)** | `pk`: `50e847cc30718331cdc08d5bd6063f701ebe180c5de6db3e80a4416ca57da854`<br>`sk`: `414736a4706a6ae34ccc8dc7a0265c239d951e66b3100c80e7ce8329aa2f5dec` |
| 42 | **`TII-63`** | `(55, 6, 2, 12, 43)` | [`sk_McEliece_63.txt`](./witnesses/sk_McEliece_63.txt) | **PASS (`1`)** | `pk`: `4f7219380f37e29a16d3db97c9cbf4e2e4f46dac7d7f772becc3cadfb4cdb7cf`<br>`sk`: `b435d1200a9b1ea5fa0db1c4c45157c5588ec9b991d013cf1207197e8b71202f` |
| 43 | **`TII-65`** | `(54, 6, 2, 12, 42)` | [`sk_McEliece_65.txt`](./witnesses/sk_McEliece_65.txt) | **PASS (`1`)** | `pk`: `1ecc33a551d7bf949c593957d349c21b7b2ab910599a3e609e08655a9c8a2f89`<br>`sk`: `edd20af9dc58308284160446f20e769dc96d2b9a7261c87f94c2f92314df82f8` |
| 44 | **`TII-66`** | `(56, 6, 3, 18, 38)` | [`sk_McEliece_66.txt`](./witnesses/sk_McEliece_66.txt) | **PASS (`1`)** | `pk`: `c49c2aa0b2107eb8be2d6b058408866a29fdf73a798953e7d03ae55e9fb4aee1`<br>`sk`: `264a1f14c310268ce962aec96f49d5504f832d1d3a68b0f87a2288425dbfd341` |
| 45 | **`TII-68`** | `(53, 6, 2, 12, 41)` | [`sk_McEliece_68.txt`](./witnesses/sk_McEliece_68.txt) | **PASS (`1`)** | `pk`: `5de5c59f71cce004cac4f209ecf10b46e8bf5352c26a20ebc27f78f8821cf86d`<br>`sk`: `9187d00804ebdf27f0c265b8aebc9d763e2c1f47724162d94e7dfa2e9cf7130b` |
| 46 | **`TII-69`** | `(57, 6, 4, 24, 33)` | [`sk_McEliece_69.txt`](./witnesses/sk_McEliece_69.txt) | **PASS (`1`)** | `pk`: `13c6d20bce9898d051b09625b426c70794a01dcef69389e1dd6412a51d7ba0de`<br>`sk`: `64449d200b79cf9d585e80022bd294efe2724f3582882e915e075d0115655399` |
| 47 | **`TII-121`** | `(120, 7, 9, 63, 57)` | [`sk_McEliece_121.txt`](./witnesses/sk_McEliece_121.txt) | **PASS (`1`)** | `pk`: `e84a02e7b44dea195ee4f538c906d9c29257d9c80d5330332bc20153328d64e5`<br>`sk`: `2f3c2b01d01b94658c57aba41bfd99c7d527973c90ecc0fdf1bbba5b279616a1` |
| 48 | **`TII-145`** | `(110, 7, 8, 56, 54)` | [`sk_McEliece_145.txt`](./witnesses/sk_McEliece_145.txt) | **PASS (`1`)** | `pk`: `cc5a0d52e04483313f8d7616a3ffe74cc1095c6f96b5dcbaaca2881cd56e4328`<br>`sk`: `f2fe1c153eb7ced1c1550ecf25d18e423ad1aa54f9073b066f209419377f267b` |
| 49 | **`TII-163`** | `(98, 7, 7, 49, 49)` | [`sk_McEliece_163.txt`](./witnesses/sk_McEliece_163.txt) | **PASS (`1`)** | `pk`: `21419fa6268ca48e9d2f0c9b71949a115bba5160d07dac552bffa27d15b4d24e`<br>`sk`: `33f81e0a72e6d2d97e8d262ec3e3d40ec941f7022c5608be7842d189504eb047` |
| 50 | **`TII-150`** | `(108, 7, 8, 56, 52)` | [`sk_McEliece_150.txt`](./witnesses/sk_McEliece_150.txt) | **PASS (`1`)** | `pk`: `8930694562de38682d55decdce1b09c60d8461806cc9f0791db79362f93827ce`<br>`sk`: `e5f406dbb421abbf56eb8fbd0572c01357420a3df04245946b179ce3c36eea24` |
| 51 | **`TII-71`** *(首破 `m=6, t=6`)* | `(60, 6, 6, 36, 24)` | [`sk_McEliece_71.txt`](./witnesses/sk_McEliece_71.txt) | **PASS (`1`)** | `pk`: `2b44940f2838b44deb860e5ba8e6e44fa7930f78d4de597a1178b32c62fc4485`<br>`sk`: `9fdb4db6068a957f62fcf24f2f2a2b91ad0542123dbcbae6fb5bec3e970e7942` |
| 52 | **`TII-106`** | `(125, 7, 10, 70, 55)` | [`sk_McEliece_106.txt`](./witnesses/sk_McEliece_106.txt) | **PASS (`1`)** | `pk`: `67b1c484c98f8fac3037f3721494100af9ae69fec9d681b07744f11c93c0c907`<br>`sk`: `6e07386715f45e73c2d7e7587444ceac4f68b85ee188741f0879cc9aaa0fbb7f` |
| 53 | **`TII-198`** *(第 53 题，全球 `150/204`)* | `(246, 8, 15, 120, 126)` | [`sk_McEliece_198.txt`](./witnesses/sk_McEliece_198.txt) | **PASS (`1`)** | `pk`: `c8db510adb4f26bfdf9a0314b7d3322005cb2134cf0144e492f4fa061ff58a78`<br>`sk`: `07978c036c0fc9b07220f9235d69b3f74cb89b34626fc92cce9b5e82b0af82fb` |
| 54 | **`TII-76`** *(首破 `m=6, t=7`)* | `(60, 6, 7, 42, 18)` | [`sk_McEliece_76.txt`](./witnesses/sk_McEliece_76.txt) | **PASS (`1`)** | `pk`: `679902862cac7ac753979ab8de826f689343166f3bcaee0f8ae0b3bebb712fc2`<br>`sk`: `8b2cceafdc8063a5d289630b9a3a8425424942a4c7166b7668823167e46a44d8` |
| 55 | **`TII-78`** *(首破 `m=6, t=8`)* | `(61, 6, 8, 48, 13)` | [`sk_McEliece_78.txt`](./witnesses/sk_McEliece_78.txt) | **PASS (`1`)** | `pk`: `6af1896ddc31e81fc44805cef75b52d37130cce0faf2ed894caeae2853145860`<br>`sk`: `9136755af3953416f04c0d70a4c40331478e8bd7631d7e8412e1b7d20a3083f2` |
| 56 | **`TII-82`** *(`GF(2^6)` 22/22 清零，全球 `153/204 = 75.0%`)* | `(60, 6, 8, 48, 12)` | [`sk_McEliece_82.txt`](./witnesses/sk_McEliece_82.txt) | **PASS (`1`)** | `pk`: `ef6b517b1a0405a867f796312f00da7e3bf18e22beec82c2be2b5f94af278b33`<br>`sk`: `2e6c8afea8e3b7851b7564e53818847124c2038ede475865c59bc0540d67f7eb` |
| 57 | **`TII-169`** *(首创 `deg2+deg3` `Sym^5`，清零 `GF(2^7), t=7`)* | `(94, 7, 7, 49, 45)` | [`sk_McEliece_169.txt`](./witnesses/sk_McEliece_169.txt) | **PASS (`1`)** | `pk`: `0a182b867040ad013d5563d37da32459d0bcca0b0d0a2999dd2d137f1d874577`<br>`sk`: `a269c3ad337812ee4a83174bc581893a1d896bfd4f2ab20cf9e7518e2d5b3c61` |
| 58 | **`TII-141`** *(`28.99M` 变量 `Sym^6` BW，低码率 `m=7, t=9`)* | `(114, 7, 9, 63, 51)` | [`sk_McEliece_141.txt`](./witnesses/sk_McEliece_141.txt) | **PASS (`1`)** | `pk`: `0ae592d99f13084b0656fab7b24c14e588aafc3e3225635d642bdb1bd8314fc9`<br>`sk`: `4768dd613861bb797ac59a403408bbe71bf485b23c434ddb6a74d826334f4195` |

---

## 三、一键独立验真（零依赖 Python 3 / 官方 SageMath）

### 方法 1：零依赖纯 Python 3 全量复核（推荐，自动验真全部 58/58 份全球首破见证）

```bash
python3 verify_all.py
```

若本地尚未缓存官方公钥，`verify_all.py` 会自动从 `ElenaKirshanova/tii_decoding_challenge` 拉取并依次核验以下四项数学条件（与 TII 官方 `check_solution_track2.sage` 严格等价）：

1. 官方 `pk_McEliece_<sec>.txt` 与 `witnesses/sk_McEliece_<sec>.txt` 的精确 SHA-256 摘要；
2. 恢复出的 Goppa 多项式 $g(X) \in \mathbb{F}_{2^m}[X]$ 首一、次数恰为 $t$、无重根（$\gcd(g, g') = 1$）且经 Rabin 检验严格不可约；
3. 支撑集 $L$ 含 $n$ 个互异 $\mathbb{F}_{2^m}$ 元素，且对所有 $i$ 满足 $g(L_i) \neq 0$；
4. 由 $(L, g)$ 构造的原始二元校验矩阵与官方公钥满足精确行空间等价：$\mathrm{RREF}(H_{\mathrm{raw}}(L, g)) = \mathrm{RREF}(H_{\mathrm{pub}})$。

### 方法 2：直接使用 TII 官方 `check_solution_track2.sage` 复核

```bash
git clone https://github.com/ElenaKirshanova/tii_decoding_challenge /tmp/tii_repo
cd /tmp/tii_repo
for sec in 231 211 204 174 184 176 167 214 140 155 154 137 131 117 104 99 81 80 79 77 74 73 72 70 41 43 44 45 46 47 48 49 50 51 52 53 55 57 58 59 60 63 65 66 68 69 121 145 163 150 71 106 198 76 78 82 169 141; do
  sage check_solution_track2.sage "$sec" "/path/to/tii-mceliece-worldfirst/witnesses/sk_McEliece_${sec}.txt"
done
# 全部 58 题均输出 1
```

---

## 四、独立复现与超大规模引擎基准（非首破，单独留档）

下表记录本平台独立求解通过 `check_key == 1`、但**已有学者或社区团队先行公开首破**的实例，严格与上文 58 项全球首破区分归档，仅作算法与工程可复现基准：

| 实例 | 参数 `(n, m, t, mt, k)` | 独立等价私钥文件 | `check_key` | 说明与先行公开致敬 |
|---|---|---|:---:|---|
| **`TII-148`** | `(256, 8, 16, 128, 128)` | [`reproductions/sk_McEliece_148.txt`](./reproductions/sk_McEliece_148.txt) | **PASS (`1`)** | **先行首破归属**：`D33BaT0`（MiniMax-M4 Max）于 2026-12-07 在 [`tii_decoding_challenge#2`](https://github.com/ElenaKirshanova/tii_decoding_challenge/issues/2) 首次公开（`sk`: `40eb45b7...`）。<br>**本方独立复现**（2026-12-11）：纯 `deg2` `Sym^5` Block Wiedemann（`297,602,656` 变量、等价稠密矩阵 `13.7 PB`，8×RTX 4090 1-bit BMMA + 64 核 AVX-512 Additive-FFT `lingen`），独立恢复**另一组等价私钥**。<br>`pk`: `1f703b9b9b2e91a0841553e0d7e5f73ee59b7d5a1d033643907c45df2d89288d`<br>`sk`: `32ccfd01f3f1c16ed2434682fbe6fb118d47dd26610d00a100b1035152f718a9` |
| **`TII-173`** | `(96, 7, 8, 56, 40)` | [`reproductions/sk_McEliece_173.txt`](./reproductions/sk_McEliece_173.txt) | **PASS (`1`)** | **先行首破归属**：Kirill Vedenev（CryptoPro / Southern Federal University）于 2026 年 10 月在 [`IACR ePrint 2026/1747`](https://eprint.iacr.org/2026/1747) 首次攻破（同时求解 `TII-173`、`TII-249`、`TII-253`）。<br>**本方独立复现**（2026-12-11）：基于 Saarinen [`ePrint 2026/1986`](https://eprint.iacr.org/2026/1986) 无平方六次 Holdout/Hermite 精确 `L_star` 压缩（`N=2,677,168`）+ 自研免锚点低秩观测子商空间配对核 + 双重叠轮零外部点 GCD/`O(1)` 模逆终结器，8×RTX 4090 全流程 `< 8` 分钟独立恢复公开等价私钥。<br>`pk`: `8f40c2e315e7f7dbd41cfdb3ee3e5aafe9abf0b06693d5225d0953916cbe79bb`<br>`sk`: `33f1b598733e45f39e9e0b5a670e9d7cbcb60f8b0f1514c1e73cc75e9ee2cde3` |

单独复核命令：

```bash
python3 verify_all.py --pk /path/to/pk_McEliece_148.txt --sk reproductions/sk_McEliece_148.txt
python3 verify_all.py --pk /path/to/pk_McEliece_173.txt --sk reproductions/sk_McEliece_173.txt
```

---

## 五、公开优先权记录与致谢

- **公开登记**：全部 58 项全球首破结果已同步提交至 TII 官方挑战跟踪 Issue：[`ElenaKirshanova/tii_decoding_challenge#1`](https://github.com/ElenaKirshanova/tii_decoding_challenge/issues/1)。
- **学术方法致谢**：`TII-173` 独立复现采用的无平方六次 Holdout/Hermite 精确 `L_star` 压缩与图铅笔定位子恢复架构建立在 Markku-Juhani O. Saarinen 的 Two-Anchor Holdout/Hermite 工作（[`ePrint 2026/1986`](https://eprint.iacr.org/2026/1986)，MIT 许可 `tii254-artifact`）、Ghoshal–Ishai–Jain–Sun（`ePrint 2026/1630`）与 Kirill Vedenev（[`ePrint 2026/1747`](https://eprint.iacr.org/2026/1747)，`TII-173` / `TII-249` 原始首破作者）之上。
- **学术预印本与引用（Zenodo 永久 DOI）**：欠定体制二元 Goppa 码代数密钥恢复理论长文已公开归档于 Zenodo（Version DOI: [`10.5281/zenodo.25068503`](https://doi.org/10.5281/zenodo.25068503)；全版本通用 Concept DOI: [`10.5281/zenodo.25068502`](https://doi.org/10.5281/zenodo.25068502)）：
  > Rui Liu, *Algebraic Key Recovery for Underdetermined Binary Goppa Codes: Symmetric Rank-1 Support-Minors, Kruskal-Katona Pivot Folding, and Characteristic-2 Cubic Polar Annihilators*, Zenodo, Dec. 2026, https://doi.org/10.5281/zenodo.25068503.
- **挑战来源致谢**：感谢 TII（Elena Kirshanova, Andre Esser 等）构建并维护公开透明的 [`ElenaKirshanova/tii_decoding_challenge`](https://github.com/ElenaKirshanova/tii_decoding_challenge) 评测基准与验真规范。
