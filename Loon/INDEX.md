# Loon 插件与规则清单

> 个人自用备份：克隆各位原作者的 Loon/Surge 插件与规则源文件，版权归原作者所有，无售卖、无任何商业用途，纯个人自用；如原作者要求删除，立即配合。
> 2026-12-25 由 Surge 整套（24 规则集 + 41 模块）搬迁生成：原作者有 Loon 版的直接克隆原版，只有 Surge 版的克隆后转换格式。文件头均注明上游与同步时间。
> 本表可直接生成网站列表页：显示名 / 文件名 / 原作者 / 来源链接 / 状态 / 一行说明。

## Loon 插件（37 个，Loon/Plugin/）

| 显示名 | 文件名 | 原作者 | 来源 | 状态 | 说明 |
|---|---|---|---|---|---|
| 1.1.1.1配置管理 | `1.1.1.1.lpx` | VirgilClyne & I-am-R-E | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 提取1.1.1.1应用配置生成Loon节点 |
| Ali-DNS over QUIC | `Ali-DNS-QUIC.lpx` | — | Surge/modules/ali-dns-quic.sgmodule | Surge转换 | 阿里DNS-over-QUIC（未经真机验证） |
| 高德地图去广告 | `Amap_remove_ads.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除开屏/首页/搜索/打车广告 |
| Hey News！ | `AppleNews.lpx` | Hey-sayiwanna（Luna转换） |  | Surge转换 | Apple News去广告+双语对照 |
| Apple News地区解锁 | `AppleNewsUnlock.lpx` | Luna自制 |  | 自制 | 地区检测改US |
| 哔哩哔哩去广告 | `Bilibili_remove_ads.lpx` | kokoryh | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 过滤B站广告、空降助手；参数5项（Surge版12项） |
| 广告平台拦截器 | `BlockAdvertisers.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 去广告依赖，须排序顶部 |
| HTTPDNS拦截器 | `Block_HTTPDNS.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 拦截App自建HTTPDNS |
| BoxJs | `BoxJs.lpx` | chavyleung | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 脚本数据管理器 |
| 车来了去广告 | `Chelaile_remove_ads.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除开屏/金刚位/文章推荐 |
| 滴滴去广告 | `DiDi_remove_ads.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除开屏/弹窗/横幅推广 |
| 🍟 Fries DNS enhanced | `Fries-DNS.plugin` | VirgilClyne | [https://github.com/VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) | Loon原版克隆 | 域名按所属DNS分流解析 |
| 🍟 Fries General Enhanced | `Fries-General.plugin` | VirgilClyne | [https://github.com/VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) | Loon原版克隆 | 跳过代理/真实IP/不可MitM名单（Surge adapted增量未并入） |
| Google搜索重定向 | `Google.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 搜索重定向至.com |
| IPA工具箱助手 | `IPATool.lpx` | 小白脸 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 下载IPA包和应用降级 |
| 京东比价 | `JD_Price.lpx` | wf021325等 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 商品详情页比价 |
| 京东去广告 | `JD_remove_ads.lpx` | RuCu6/Maasea | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除京东开屏广告 |
| 美颜相机去广告 | `MeituMYXJ_remove_ads.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除开屏/弹窗广告 |
| 代理链路检测 | `NodeLinkCheck.lpx` | I-am-R-E | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 查看节点代理走向 |
| 节点检测工具 | `Node_detection_tool.lpx` | xream/Keywos | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 地理位置/解锁/入口落地查询（替代Surge面板类） |
| DNS防泄露 | `Prevent_DNS_Leaks.lpx` | 非正常人类研究中心 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | DNS防泄露 |
| 可莉广告过滤器 | `Remove_ads_by_keli.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 可莉自用广告过滤器 |
| Script-Hub | `Script-Hub.lpx` | xream等 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | Rewrite/Rule/脚本格式转换 |
| Siri大模型 | `Siri.LLM.lpx` | SirilLM | [https://github.com/SirilLM/siri-llm](https://github.com/SirilLM/siri-llm) | Loon原版克隆 | Siri问答/画图改用自备大模型（iOS 27.3.1已失效） |
| Spotify Premium | `Spotify.lpx` | LinkPass888（Luna转换） |  | Surge转换 | 会员配置/去广告/歌词补全 |
| Spotify歌词增强 | `Spotify_lyrics_translation.lpx` | VirgilClyne | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 外语歌词翻译简中双语 |
| Spotify去广告 | `Spotify_remove_ads.lpx` | 001ProMax | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除播放广告 |
| Sub-Store | `Sub-Store.lpx` | Peng-YM | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 高级订阅管理工具 |
| 淘宝去广告 | `Taobao_remove_ads.lpx` | RuCu6 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 过滤淘宝开屏广告 |
| Telegram重定向 | `TelegramRedirect.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 多TG客户端短链跳转 |
| TestFlight地区解锁 | `TestFlightRegionUnlock.lpx` | 可莉 iKeLee | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 解除TF区域限制 |
| WARP节点查询 | `WARP_Node_Query.lpx` | VirgilClyne & I-am-R-E | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 显示WARP节点信息 |
| YouTube双语翻译 | `YouTubeSubtitlesTranslation.lpx` | VirgilClyne | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 字幕双语翻译（勿与DualSubs同开） |
| YouTube去广告 | `YouTube_remove_ads.lpx` | Maasea等 | [https://hub.kelee.one](https://hub.kelee.one) | Loon原版克隆 | 移除视频/Shorts广告+画中画 |
| iRingo定位服务 | `iRingo.LocationService.lpx` | VirgilClyne | Surge/modules/iringo-location.sgmodule | Surge转换 | 地区检测/调度器融合（未经真机验证） |
| iRingo WeatherKit | `iRingo.WeatherKit.lpx` | VirgilClyne等 | [https://github.com/NSRingo/WeatherKit/releases](https://github.com/NSRingo/WeatherKit/releases) | Loon原版克隆 | 解锁天气功能/改空气质量（Release v4.0.0-beta5，12参数） |
| Skip Proxy | `skip-proxy.lpx` | mieqq/Tartarus2014 | [https://github.com/Tartarus2014/Loon-Script](https://github.com/Tartarus2014/Loon-Script) | Loon原版克隆 | 跳过部分应用代理检测 |

## Loon 规则（24 条，Loon/Rule/）

| 显示名 | 文件名 | 原作者 | 来源 | 状态 | 说明 |
|---|---|---|---|---|---|
| AI | `AI.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/AI.lsr](https://rule.kelee.one/Loon/AI.lsr) | Loon原版克隆+Luna补段 | AI服务分流 |
| ASN.China | `ASN.China.lsr` | VirgilClyne | [https://github.com/VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) | Surge转换 | 中国ASN直连 |
| Apple | `Apple.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/Apple.lsr](https://rule.kelee.one/Loon/Apple.lsr) | Loon原版克隆 | Apple服务 |
| AppleIntelligence | `AppleIntelligence.lsr` | Roddy-D | [https://github.com/Roddy-D/Rules](https://github.com/Roddy-D/Rules) | 已有（与Surge版不一致） | Apple智能/GPT扩展走美国节点 |
| BiliBili | `BiliBili.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 哔哩哔哩 |
| China | `China.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 国内域名直连（10.8万条） |
| ChinaCIDR | `ChinaCIDR.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 国内IP段直连 |
| ChinaMedia | `ChinaMedia.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 国内媒体 |
| Disney | `Disney.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | Disney+ |
| Game | `Game.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 游戏平台 |
| GlobalMedia | `GlobalMedia.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 国际媒体 |
| Google | `Google.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/Google.lsr](https://rule.kelee.one/Loon/Google.lsr) | Loon原版克隆 | Google服务 |
| MercedesBenz | `MercedesBenz.lsr` | 自制 |  | 已有（Surge版子集） | 奔驰App直连 |
| Microsoft | `Microsoft.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/Microsoft.lsr](https://rule.kelee.one/Loon/Microsoft.lsr) | Loon原版克隆 | Microsoft服务 |
| Netflix | `Netflix.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | Netflix |
| PayPal | `PayPal.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | PayPal |
| Proxy | `Proxy.lsr` | Rabbit-Spec | [https://github.com/Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | Surge转换 | 境外代理域名（2.7万条） |
| SKK-Reject | `SKK-Reject.lsr` | Sukka | [https://ruleset.skk.moe](https://ruleset.skk.moe) | Surge转换 | 广告/跟踪拦截（含DOMAIN-WILDCARD需新版Loon） |
| SKK-Reject-DomainSet | `SKK-Reject-DomainSet.lsr` | Sukka | [https://ruleset.skk.moe](https://ruleset.skk.moe) | Surge转换展开 | 域名集拦截展开15.2万条 |
| Spotify | `Spotify.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/Spotify.lsr](https://rule.kelee.one/Loon/Spotify.lsr) | Loon原版克隆 | Spotify |
| Telegram | `Telegram.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/Telegram.lsr](https://rule.kelee.one/Loon/Telegram.lsr) | Loon原版克隆 | Telegram |
| TikTok | `TikTok.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/TikTok.lsr](https://rule.kelee.one/Loon/TikTok.lsr) | Loon原版克隆 | TikTok |
| Twitter | `Twitter.lsr` | 可莉/blackmatrix7 | [https://rule.kelee.one/Loon/Twitter.lsr](https://rule.kelee.one/Loon/Twitter.lsr) | Loon原版克隆 | Twitter/X |
| YouTube | `YouTube.lsr` | 可莉 iKeLee | [https://rule.kelee.one/Loon/YouTube.lsr](https://rule.kelee.one/Loon/YouTube.lsr) | Loon原版克隆 | YouTube |

## 无法转换（Surge 专有，Loon 无对应机制）

| Surge 模块 | 原作者 | 原因 | Loon 替代 |
|---|---|---|---|
| interface-info | xream | Surge Panel 面板脚本 | Node_detection_tool.lpx |
| network-info | keywos/xream | Panel + network-changed 事件，25 参数 | Node_detection_tool.lpx |
| stream-unlock-check | Rabbit-Spec | Surge Panel 脚本 | Node_detection_tool.lpx 解锁检测 |
| surge-pro | Rabbit-Spec | Surge 启动时间面板 | 无 |

## 已知差异（待定）

- Bilibili Loon 版参数 5 项，Surge 克隆版 12 项（含 CDN/P2P/热搜/创作中心），功能不等同。
- 可莉 backup 20 个插件为旧版副本；hub.kelee.one 上游已更新（脚本 URL 迁移等），是否换新版待定。
- Fries-General 的 Surge adapted 增量（Apple 分流/Ponte/MITM 排除）未并入 Loon 上游版。
- AppleIntelligence.lsr / MercedesBenz.lsr 为既有文件，与 Surge 版条目不一致，未覆盖。
- Ali-DNS-QUIC、iRingo.LocationService 为 Surge 转换，未经真机验证。
- YouTube 双语翻译与 DualSubs 功能重叠，勿同时启用（DualSubs 未克隆入 Plugin/）。
