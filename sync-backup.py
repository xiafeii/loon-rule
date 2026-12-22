#!/usr/bin/env python3
"""Weekly sync: re-download original rule/plugin sources, report changed files.
Kelee files synced from public mirrors: deanxizian/loon_to_surge (plugins), IamNewHands/loon-rules (rules), Tempoit/loon-kelee-archive (scripts).
"""
import subprocess, pathlib, hashlib, sys
FILES = {
 "rules/MercedesBenz.lsr": "https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Loon/Rule/MercedesBenz.lsr",
 "rules/ASN.China.list": "https://github.com/VirgilClyne/GetSomeFries/raw/main/ruleset/ASN.China.list",
 "plugins/Spotify.lpx": "https://raw.githubusercontent.com/xiafeii/proxy-rules/main/Loon/Plugin/Spotify.lpx",
 "plugins/Siri.LLM.lpx": "https://raw.githubusercontent.com/SirilLM/siri-llm/main/Siri.LLM.lpx",
 "plugins/unicom.lpx": "https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/unicom/unicom.lpx",
 "plugins/cmcc.lpx": "https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/cmcc/cmcc.lpx",
 "plugins/iRingo.WeatherKit.dev.plugin": "https://gist.githubusercontent.com/VirgilClyne/862db28df04be7523476d10b61b128f2/raw/iRingo.WeatherKit.dev.plugin",
 "plugins/skip-proxy.lpx": "https://raw.githubusercontent.com/Tartarus2014/Loon-Script/refs/heads/master/Plugin/skip-proxy.lpx",
 "plugins/boxjs.rewrite.loon.plugin": "https://github.com/chavyleung/scripts/raw/master/box/rewrite/boxjs.rewrite.loon.plugin",
 "plugins/YouTube.lpx": "https://raw.githubusercontent.com/IU19930516YPF/Loon-AdBlock/main/plugin/YouTube.lpx",
 "plugins/DualSubs.YouTube.plugin": "https://github.com/DualSubs/YouTube/releases/download/v1.6.1/DualSubs.YouTube.plugin",
 "scripts/Spotify/Spotify-ads.js": "https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-ads.js?v=20261218.3",
 "scripts/Spotify/Spotify-home.js": "https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-home.js?v=20261218.3",
 "scripts/Spotify/Spotify-lyrics.js": "https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-lyrics.js?v=20261218.3",
 "scripts/Spotify/Spotify-proto.js": "https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-proto.js?v=20261218.3",
 "scripts/Spotify/Spotify-search.js": "https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-search.js?v=20261218.3",
 "scripts/SiriLLM/SiriLLM.account.js": "https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.account.js",
 "scripts/SiriLLM/SiriLLM.image.js": "https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.image.js",
 "scripts/SiriLLM/SiriLLM.request.js": "https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.request.js",
 "scripts/SiriLLM/SiriLLM.web.js": "https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.web.js",
 "scripts/unicom/unicom.js": "https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/unicom/unicom.js",
 "scripts/cmcc/cmcc.js": "https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/cmcc/cmcc.js",
 "scripts/iRingo-WeatherKit/request.dev.bundle.js": "https://gist.githubusercontent.com/VirgilClyne/862db28df04be7523476d10b61b128f2/raw/request.dev.bundle.js",
 "scripts/iRingo-WeatherKit/response.dev.bundle.js": "https://gist.githubusercontent.com/VirgilClyne/862db28df04be7523476d10b61b128f2/raw/response.dev.bundle.js",
 "scripts/BoxJs/chavy.boxjs.js": "https://raw.githubusercontent.com/chavyleung/scripts/master/box/chavy.boxjs.js",
 "scripts/YouTube/YouTube-response.js": "https://raw.githubusercontent.com/IU19930516YPF/Loon-AdBlock/main/script/YouTube-response.js?v=1",
 "scripts/DualSubs/Composite.Subtitles.response.bundle.js": "https://github.com/DualSubs/Universal/releases/latest/download/Composite.Subtitles.response.bundle.js",
 "scripts/DualSubs/Translate.response.bundle.js": "https://github.com/DualSubs/Universal/releases/latest/download/Translate.response.bundle.js",
 "scripts/DualSubs/DualSubs.YouTube.PreferencePanes.json": "https://github.com/DualSubs/YouTube/releases/download/v1.6.1/DualSubs.YouTube.PreferencePanes.json",
 "scripts/DualSubs/request.bundle.js": "https://github.com/DualSubs/YouTube/releases/download/v1.6.1/request.bundle.js",
 "scripts/DualSubs/response.bundle.js": "https://github.com/DualSubs/YouTube/releases/download/v1.6.1/response.bundle.js",
 "scripts/DualSubs/api.js": "https://github.com/NSNanoCat/PreferencePanes/releases/latest/download/api.js",
 "kelee-plugins/IPATool.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/IPATool.lpx",
 "kelee-plugins/TelegramRedirect.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/TelegramRedirect.lpx",
 "kelee-plugins/Google.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Google.lpx",
 "kelee-plugins/Amap_remove_ads.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Amap_remove_ads.lpx",
 "kelee-plugins/Spotify_remove_ads.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Spotify_remove_ads.lpx",
 "kelee-plugins/Spotify_lyrics_translation.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Spotify_lyrics_translation.lpx",
 "kelee-plugins/Remove_ads_by_keli.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Remove_ads_by_keli.lpx",
 "kelee-plugins/JD_Price.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/JD_Price.lpx",
 "kelee-plugins/JD_remove_ads.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/JD_remove_ads.lpx",
 "kelee-plugins/Bilibili_remove_ads.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Bilibili_remove_ads.lpx",
 "kelee-plugins/WARP_Node_Query.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/WARP_Node_Query.lpx",
 "kelee-plugins/1.1.1.1.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/1.1.1.1.lpx",
 "kelee-plugins/Block_HTTPDNS.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Block_HTTPDNS.lpx",
 "kelee-plugins/BlockAdvertisers.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/BlockAdvertisers.lpx",
 "kelee-plugins/Prevent_DNS_Leaks.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Prevent_DNS_Leaks.lpx",
 "kelee-plugins/NodeLinkCheck.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/NodeLinkCheck.lpx",
 "kelee-plugins/Node_detection_tool.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Node_detection_tool.lpx",
 "kelee-plugins/TestFlightRegionUnlock.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/TestFlightRegionUnlock.lpx",
 "kelee-plugins/Sub-Store.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Sub-Store.lpx",
 "kelee-plugins/Script-Hub.lpx": "https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Loon/Script-Hub.lpx",
 "kelee-rules/Nintendo.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Nintendo.lsr",
 "kelee-rules/Apple.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Apple.lsr",
 "kelee-rules/SpeedtestChina.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/SpeedtestChina.lsr",
 "kelee-rules/Microsoft.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Microsoft.lsr",
 "kelee-rules/Spotify.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Spotify.lsr",
 "kelee-rules/AI.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/AI.lsr",
 "kelee-rules/GitHub.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/GitHub.lsr",
 "kelee-rules/Twitter.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Twitter.lsr",
 "kelee-rules/YouTube.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/YouTube.lsr",
 "kelee-rules/Google.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Google.lsr",
 "kelee-rules/Telegram.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/Telegram.lsr",
 "kelee-rules/TikTok.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/TikTok.lsr",
 "kelee-rules/SpeedtestInternational.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/SpeedtestInternational.lsr",
 "kelee-rules/LAN_SPLITTER.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/LAN_SPLITTER.lsr",
 "kelee-rules/REGION_SPLITTER.lsr": "https://raw.githubusercontent.com/IamNewHands/loon-rules/main/loon/REGION_SPLITTER.lsr",
 "kelee-scripts/Bilibili/Bilibili_json_kokoryh.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_json_kokoryh.js",
 "kelee-scripts/Bilibili/Bilibili_proto_request_kokoryh.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_request_kokoryh.js",
 "kelee-scripts/Bilibili/Bilibili_proto_response_kokoryh.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_response_kokoryh.js",
 "kelee-scripts/IPATool/AppStoreAPI.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/AppStoreAPI.js",
 "kelee-scripts/IPATool/Installer.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/Installer.js",
 "kelee-scripts/JD/JD_Price.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_Price.js",
 "kelee-scripts/JD/JD_remove_ads.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_remove_ads.js",
 "kelee-scripts/NodeLinkCheck/NodeLinkCheck.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/NodeLinkCheck/NodeLinkCheck.js",
 "kelee-scripts/Node_detection_tool/LocationDetection.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Node_detection_tool/LocationDetection.js",
 "kelee-scripts/Node_detection_tool/NetworkEntryAndExitQueries.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Node_detection_tool/NetworkEntryAndExitQueries.js",
 "kelee-scripts/Node_detection_tool/NodeUnlockDetection.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Node_detection_tool/NodeUnlockDetection.js",
 "kelee-scripts/Spotify/External_Lyrics_response.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/External_Lyrics_response.js",
 "kelee-scripts/Spotify/Spotify_remove_ads.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_remove_ads.js",
 "kelee-scripts/Spotify/Spotify_request.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_request.js",
 "kelee-scripts/Spotify/Spotify_response.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_response.js",
 "kelee-scripts/Spotify/Translate_response.js": "https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Translate_response.js",
 "kelee-scripts/Sub-Store/cron-sync-artifacts.min.js": "https://github.com/sub-store-org/Sub-Store/releases/latest/download/cron-sync-artifacts.min.js",
 "kelee-scripts/Sub-Store/sub-store-0.min.js": "https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-0.min.js",
 "kelee-scripts/Sub-Store/sub-store-1.min.js": "https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-1.min.js",
 "kelee-scripts/Script-Hub/Rewrite-Parser.js": "https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/Rewrite-Parser.js",
 "kelee-scripts/Script-Hub/rule-parser.js": "https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/rule-parser.js",
 "kelee-scripts/Script-Hub/script-converter.js": "https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-converter.js",
 "kelee-scripts/Script-Hub/script-hub.js": "https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-hub.js",
 "kelee-scripts/Cloudflare/1.1.1.1.panel.js": "https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.panel.js",
 "kelee-scripts/Cloudflare/1.1.1.1.request.js": "https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.request.js",
 "kelee-scripts/Cloudflare/1.1.1.1.response.js": "https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.response.js",
}
base = pathlib.Path.home() / "workspace/proxy-rules/Loon/backup"
changed, failed = [], []
for rel, url in FILES.items():
    out = base / rel
    old = hashlib.sha256(out.read_bytes()).hexdigest() if out.exists() else None
    tmp = out.with_suffix(out.suffix + ".tmp")
    r = subprocess.run(["curl", "-sL", "--max-time", "30", "-o", str(tmp), "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    if r.stdout != "200" or not tmp.exists() or tmp.stat().st_size == 0:
        failed.append(f"{rel} HTTP {r.stdout}")
        tmp.unlink(missing_ok=True)
        continue
    new = hashlib.sha256(tmp.read_bytes()).hexdigest()
    if new != old:
        tmp.replace(out)
        changed.append(rel)
    else:
        tmp.unlink()
print("CHANGED:", " ".join(changed) if changed else "none")
if failed:
    print("FAILED:", "; ".join(failed))
sys.exit(0)
