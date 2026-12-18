# loon-rule

个人整理的 Loon / Surge 规则与模块，Surge 与 Loon 分开存放。

## Loon

### 规则（Rule）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Loon/Rule/MercedesBenz.lsr` | 梅赛德斯-奔驰 App 直连规则（2026-12-18 实抓整理，含高德/个推/LaunchDarkly 等第三方依赖），policy 选 DIRECT | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Loon/Rule/MercedesBenz.lsr |
| `Loon/Rule/AppleIntelligence.lsr` | Apple Intelligence 相关域名走美国节点 | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Loon/Rule/AppleIntelligence.lsr |

## Surge

### 模块（Module）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Surge/Module/中国联通.sgmodule` | 中国联通签到（每日 9:30，Cookie 只存手机本地，模块不含 Cookie） | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Surge/Module/中国联通.sgmodule |
| `Surge/Module/中国移动.sgmodule` | 中国移动签到（每日 8:20，同上） | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Surge/Module/中国移动.sgmodule |
| `Surge/Module/YouTube.Enhance.sgmodule` | YouTube 去广告（Maasea 版，脚本引上游自动更新） | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Surge/Module/YouTube.Enhance.sgmodule |

### 规则（Rule）

| 文件 | 说明 | 导入 |
|---|---|---|
| `Surge/Rule/Twitter.list` | Twitter/X 分流规则（blackmatrix7 原样镜像） | https://raw.githubusercontent.com/xiafeii/loon-rule/main/Surge/Rule/Twitter.list |
