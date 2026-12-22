# proxy-rules

> 本仓库为个人自用备份：备份可莉大佬（iKeLee）及其他各位大佬的 Loon/Surge 插件与规则源文件，版权归原作者所有，仅供个人存档学习，请勿二次分发；如原作者要求删除，立即配合。


个人整理的 Loon / Surge 规则与模块，Surge 与 Loon 分开存放。

## Loon

### 规则（Rule）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Loon/Rule/MercedesBenz.lsr` | 梅赛德斯-奔驰 App 直连规则（2026-12-18 实抓整理，含高德/个推/LaunchDarkly 等第三方依赖），policy 选 DIRECT | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Loon/Rule/MercedesBenz.lsr |
| `Loon/Rule/AppleIntelligence.lsr` | Apple Intelligence 相关域名走美国节点 | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Loon/Rule/AppleIntelligence.lsr |

## Surge

### 模块（Module）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Surge/Module/unicom.sgmodule` | 中国联通签到（每日 9:30，Cookie 只存手机本地，模块不含 Cookie） | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Surge/Module/unicom.sgmodule |
| `Surge/Module/cmcc.sgmodule` | 中国移动签到（每日 8:20，同上） | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Surge/Module/cmcc.sgmodule |
| `Surge/Module/YouTube.Enhance.sgmodule` | YouTube 去广告（Maasea 版，脚本引上游自动更新） | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Surge/Module/YouTube.Enhance.sgmodule |

### 规则（Rule）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Surge/Rule/Twitter.list` | Twitter/X 分流规则（blackmatrix7 原样镜像） | https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Surge/Rule/Twitter.list |

### 插件（Plugin）

| 文件 | 说明 |
|---|---|
| `Loon/Plugin/Spotify.lpx` | Spotify Premium/去广告/歌词翻译（LinkPass888 Surge 模块转 Loon） |
| `Loon/Plugin/AppleNews.lpx` | Apple News 中英双语（Hey-sayiwanna 转 Loon） |
| `Loon/Plugin/AppleNewsUnlock.lpx` + `gcc-us.js` | Apple News 地区解锁尝试（iOS 26+ 实测无效，留档） |

### 备份（Loon/backup/，每周日自动同步）

原作者源文件克隆存档，手机上仍用原地址自动更新，备份防原作者删除：

- `rules/` 2 份 + `plugins/` 9 个 + `scripts/` 21 份（非可莉作者）
- `kelee-plugins/` 20 个（源：deanxizian/loon_to_surge 镜像）
- `kelee-rules/` 15 条（源：IamNewHands/loon-rules 镜像）
- `kelee-scripts/` 26 份（可莉脚本源：Tempoit/loon-kelee-archive；Sub-Store/Script-Hub/Cloudflare 脚本为原作者仓库）
- 已装清单见 `Loon/INDEX.md`

## 事先声明

本仓库事先声明：**无售卖，无任何商业用途，纯个人自用。**所有克隆、引用的插件与规则，版权均归原作者所有，本人仅做存档以防原链接失效；如有原作者不同意或要求删除，立即配合删除。

### 原作者名单（克隆/引用来源）

- 可莉 iKeLee（插件中心 hub.kelee.one、rule.kelee.one）：20 个插件、15 条规则及相关脚本；镜像来源 @deanxizian（loon_to_surge）、@IamNewHands（loon-rules）、@Tempoit（loon-kelee-archive）
- @VirgilClyne 薯条（iRingo 天气、DualSubs、GetSomeFries ASN 规则、Cloudflare 1.1.1.1 脚本）
- @SirilLM（Siri.LLM 大模型插件）
- @LinkPass888 / @Reukix（Spotify 模块，MIT）
- @Hey-sayiwanna（Apple News 双语模块）
- @MaYIHEI（中国联通/中国移动签到）
- @Tartarus2014（skip-proxy）
- @chavyleung（BoxJs）
- @IU19930516YPF / Maasea（YouTube 去广告）
- @DualSubs 项目组（YouTube 双语字幕）
- @sub-store-org（Sub-Store）
- @Script-Hub-Org（Script-Hub）
- @blackmatrix7（Twitter 分流规则）
- kokoryh（Bilibili 相关脚本，见可莉插件引用）
- 本人 @xiafeii 整理：MercedesBenz.lsr、AppleIntelligence.lsr、Spotify/AppleNews 的 Loon 转换版

### 备份（Surge/backup/，每周日自动同步）

手机已装模块（启用 33 + 禁用 5，内部模块除外）原作者源文件克隆存档，清单见 `Surge/INDEX.md`：

- `modules/` 35 份 .sgmodule：可莉系 20 个（源：hub.kelee.one，经公开镜像 @deanxizian/loon_to_surge 同步）；原作者直连 10 个（@SirilLM、@VirgilClyne、@NSRingo、@Maasea、@LinkPass888 Spotify Premium、@Rabbit-Spec、@xream）；@MaYIHEI 中国移动/联通为原作者 Loon 插件克隆（`loon-original/`）自动转换；无源 4 个为手机已装原文存档（Cloudflare WARP、0 TUN Only、Google重定向、Ali-DNS over QUIC）
- `scripts/` 52 份模块引用的原作者脚本（可莉脚本经公开镜像 @Tempoit/loon-kelee-archive 同步）
- `rules/` 20 份分流规则集（@Rabbit-Spec 19 份 + @blackmatrix7 Twitter 1 份；Google/ChinaASN 为拟新增已先备份）
- 每周日 `sync-surge.py` 随原作者更新，变化时旧版保留为同名 `.prev`（一代）

- `Surge/modules/`：已装模块的改分类副本（英文/拼音文件名）（去广告/工具两类，与原作者版仅 `#!category` 不同），一键安装页逐个重装用。
