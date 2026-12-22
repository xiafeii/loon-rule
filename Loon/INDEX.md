# 我的 Loon 规则与插件清单

> 本仓库为个人自用备份：备份可莉大佬（iKeLee）及其他各位大佬的 Loon/Surge 插件与规则源文件，版权归原作者所有，仅供个人存档学习，请勿二次分发；如原作者要求删除，立即配合。


2026-12-20 更新（据当日配置文件）。只记名称与作者项目，不含订阅、证书等敏感信息。

## 远程规则（17 条）

| 名称 | 策略 | 作者/项目 | 状态 |
|---|---|---|---|
| MercedesBenz.lsr（奔驰 App 直连） | DIRECT | 自己整理（xiafeii/proxy-rules） | 开 |
| Nintendo.lsr | 香港时延优选 | 可莉 iKeLee（rule.kelee.one） | 开 |
| Apple.lsr | DIRECT | 可莉 iKeLee | 开 |
| SpeedtestChina.lsr | DIRECT | 可莉 iKeLee | 开 |
| Microsoft.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| Spotify.lsr | 台湾时延优选 | 可莉 iKeLee | 开 |
| AI.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| GitHub.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| Twitter.lsr | 日本时延优选 | 可莉 iKeLee | 开 |
| YouTube.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| Google.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| Telegram.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| TikTok.lsr | 美国时延优选 | 可莉 iKeLee | 开 |
| SpeedtestInternational.lsr | DIRECT | 可莉 iKeLee | 开 |
| LAN_SPLITTER.lsr | DIRECT | 可莉 iKeLee | 开 |
| ASN.China.list | DIRECT | VirgilClyne（薯条，GetSomeFries） | 开 |
| REGION_SPLITTER.lsr（CN REGION） | DIRECT | 可莉 iKeLee | 开 |

## 插件（29 个）

| 名称 | 作者/项目 | 状态 |
|---|---|---|
| Spotify.lpx（Premium/去广告/歌词翻译） | LinkPass888/Surge 转 Loon（xiafeii/proxy-rules） | 开 |
| Siri.LLM（Siri 大模型） | SirilLM/siri-llm | 开 |
| 中国联通签到 | MaYIHEI/paperclip | 关 |
| 中国移动签到 | MaYIHEI/paperclip | 关 |
| iRingo WeatherKit（天气） | VirgilClyne（薯条，iRingo） | 开 |
| IPATool | 可莉 iKeLee | 开 |
| TelegramRedirect（TG 跳转） | 可莉 iKeLee | 开 |
| Google | 可莉 iKeLee | 开 |
| skip-proxy | Tartarus2014/Loon-Script | 开 |
| Amap_remove_ads（高德去广告） | 可莉 iKeLee | 关 |
| Spotify_remove_ads | 可莉 iKeLee | 关 |
| Spotify_lyrics_translation（歌词翻译） | 可莉 iKeLee | 关 |
| BoxJs | chavyleung/scripts | 开 |
| Remove_ads_by_keli（可莉去广告） | 可莉 iKeLee | 开 |
| JD_Price（京东比价） | 可莉 iKeLee | 开 |
| JD_remove_ads（京东去广告） | 可莉 iKeLee | 开 |
| Bilibili_remove_ads（B站去广告） | 可莉 iKeLee | 开 |
| YouTube 去广告 | IU19930516YPF/Loon-AdBlock（Maasea 脚本） | 开 |
| DualSubs YouTube 双语字幕 v1.6.1 | DualSubs（薯条 VirgilClyne） | 开 |
| WARP_Node_Query | 可莉 iKeLee | 开 |
| 1.1.1.1 | 可莉 iKeLee | 开 |
| Block_HTTPDNS | 可莉 iKeLee | 开（pin） |
| BlockAdvertisers | 可莉 iKeLee | 开（pin） |
| Prevent_DNS_Leaks | 可莉 iKeLee | 开 |
| NodeLinkCheck（节点链路检测） | 可莉 iKeLee | 开 |
| Node_detection_tool（节点检测） | 可莉 iKeLee | 开 |
| TestFlightRegionUnlock（TF 区域解锁） | 可莉 iKeLee | 开 |
| Sub-Store | 可莉 iKeLee（Sub-Store 项目） | 开 |
| Script-Hub | 可莉 iKeLee（Script-Hub 项目） | 开 |

## 本地规则要点

- 个推放行：`DOMAIN-KEYWORD,gepush,DIRECT` + `DOMAIN-SUFFIX,getui.com,DIRECT`（本地规则压过插件 REJECT，保奔驰推送）
- 定位服务拦截：gs-loc 相关 REJECT
- 华米账号直连：account.huami.com / api-user.huami.com
- 美国时延优选关键词：nsloon、huangguoai、proton、easy2023、muse、meta、fbcdn、facebook、greasyfork.org、patreon、kelee
- 全球手动策略关键词：steam、ubisoft、oracle、ikuuu、tradingview、sehuatang 等
- 直连关键词：123ths、10jqka、hexin、chinacloudapi、cnprod2userpicture、163cdn、itunes 等
- 地区筛选器：欧洲/亚太/美国/台湾/日本/韩国/新国/香港/全球节点（NameRegex，排除回国/校园/游戏节点）
- 策略组：全球手动 + 各地区时延优选/手动 + 兜底后备（香港→台湾→日本→韩国→新国→美国→DIRECT）

## 脚本源文件（已备份）

非可莉插件引用的 21 份 JS/JSON 脚本源文件备份在 `Loon/backup/scripts/`（Spotify 5、SiriLLM 4、DualSubs 6、iRingo 天气 2、联通/移动/BoxJs/YouTube 各 1），每周同步一并检查。只备插件文件不够：原作者删脚本后插件即失效。

## 可莉源文件（仅清单，不备份源文件）

可莉 kelee.one 禁止二次分发、直接下载 403，以下只记原地址，靠 Loon 自动更新：

### 规则（15 条）
Nintendo / Apple / SpeedtestChina / Microsoft / Spotify / AI / GitHub / Twitter / YouTube / Google / Telegram / TikTok / SpeedtestInternational / LAN_SPLITTER / REGION_SPLITTER
地址规律：`https://rule.kelee.one/Loon/<名称>.lsr` 或 `https://kelee.one/Tool/Loon/Lsr/<名称>.lsr`

### 插件（20 个）
IPATool / TelegramRedirect / Google / Amap_remove_ads（关）/ Spotify_remove_ads（关）/ Spotify_lyrics_translation（关）/ Remove_ads_by_keli / JD_Price / JD_remove_ads / Bilibili_remove_ads / WARP_Node_Query / 1.1.1.1 / Block_HTTPDNS / BlockAdvertisers / Prevent_DNS_Leaks / NodeLinkCheck / Node_detection_tool / TestFlightRegionUnlock / Sub-Store / Script-Hub
地址规律：`https://kelee.one/Tool/Loon/Lpx/<名称>.lpx`
