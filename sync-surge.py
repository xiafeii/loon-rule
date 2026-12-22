#!/usr/bin/env python3
"""Weekly sync: Surge module/script backup sources. On change, keep previous version as <file>.prev (one generation)."""
import subprocess, pathlib, hashlib, sys, shutil
FILES = {
 '模块/BoxJs.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/BoxJs.sgmodule',
 '模块/DNS防泄露.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/DNS%E9%98%B2%E6%B3%84%E9%9C%B2.sgmodule',
 '模块/HTTPDNS拦截器.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/HTTPDNS%E6%8B%A6%E6%88%AA%E5%99%A8.sgmodule',
 '模块/IPA工具箱助手.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/IPA%E5%B7%A5%E5%85%B7%E7%AE%B1%E5%8A%A9%E6%89%8B.sgmodule',
 '模块/Script-Hub.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Script-Hub.sgmodule',
 '模块/Siri 大模型.sgmodule': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/Siri.LLM.sgmodule',
 '模块/Spotify(_=iOS15).sgmodule': 'https://raw.githubusercontent.com/app2smile/rules/master/module/spotify.module',
 '模块/Spotify去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Spotify%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/Spotify歌词增强.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Spotify%E6%AD%8C%E8%AF%8D%E5%A2%9E%E5%BC%BA.sgmodule',
 '模块/Sub-Store.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Sub-Store.sgmodule',
 '模块/Surge Pro.sgmodule': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Surge-Pro/Moore/SurgePro.sgmodule',
 '模块/YouTube双语翻译.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/YouTube%E5%8F%8C%E8%AF%AD%E7%BF%BB%E8%AF%91.sgmodule',
 '模块/Youtube (Music) Enhance.sgmodule': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/YouTube.Enhance.sgmodule',
 '模块/京东去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BA%AC%E4%B8%9C%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/京东比价.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BA%AC%E4%B8%9C%E6%AF%94%E4%BB%B7.sgmodule',
 '模块/代理链路检测.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BB%A3%E7%90%86%E9%93%BE%E8%B7%AF%E6%A3%80%E6%B5%8B.sgmodule',
 '模块/可莉广告过滤器.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E5%8F%AF%E8%8E%89%E5%B9%BF%E5%91%8A%E8%BF%87%E6%BB%A4%E5%99%A8.sgmodule',
 '模块/哔哩哔哩去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E5%93%94%E5%93%A9%E5%93%94%E5%93%A9%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/广告平台拦截器.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E5%B9%BF%E5%91%8A%E5%B9%B3%E5%8F%B0%E6%8B%A6%E6%88%AA%E5%99%A8.sgmodule',
 '模块/流媒体解锁检测.sgmodule': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Stream-All/Moore/Stream-All.sgmodule',
 '模块/淘宝去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E6%B7%98%E5%AE%9D%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/滴滴出行去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E6%BB%B4%E6%BB%B4%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/网络信息 𝕏.sgmodule': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/network-info/net-lsp-x.sgmodule',
 '模块/网络接口信息.sgmodule': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/interface-info/interface-info.sgmodule',
 '模块/美颜相机去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E7%BE%8E%E9%A2%9C%E7%9B%B8%E6%9C%BA%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/车来了去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E8%BD%A6%E6%9D%A5%E4%BA%86%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/高德地图去广告.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E9%AB%98%E5%BE%B7%E5%9C%B0%E5%9B%BE%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 '模块/\uf8ff iRingo_ 🌤 \uf8ffWeatherKit.sgmodule': 'https://raw.githubusercontent.com/NSRingo/WeatherKit/main/modules/iRingo.WeatherKit.Rewrite.sgmodule',
 '模块/🍟 Fries_ 🌐 DNS enhanced.sgmodule': 'https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/sgmodule/DNS.sgmodule',
 '脚本/Bilibili/Bilibili_json_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_json_kokoryh.js',
 '脚本/Bilibili/Bilibili_proto_request_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_request_kokoryh.js',
 '脚本/Bilibili/Bilibili_proto_response_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_response_kokoryh.js',
 '脚本/Chelaile/Chelaile_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Chelaile/Chelaile_remove_ads.js',
 '脚本/IPATool/AppStoreAPI.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/AppStoreAPI.js',
 '脚本/IPATool/Installer.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/Installer.js',
 '脚本/JD/JD_Price.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_Price.js',
 '脚本/JD/JD_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_remove_ads.js',
 '脚本/MeituMYXJ/MeituMYXJ_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/MeituMYXJ/MeituMYXJ_remove_ads.js',
 '脚本/NodeLinkCheck/NodeLinkCheck.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/NodeLinkCheck/NodeLinkCheck.js',
 '脚本/Script-Hub/main/Rewrite-Parser.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/Rewrite-Parser.js',
 '脚本/Script-Hub/main/rule-parser.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/rule-parser.js',
 '脚本/Script-Hub/main/script-converter.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-converter.js',
 '脚本/Script-Hub/main/script-hub.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-hub.js',
 '脚本/Script/Youtube/youtube.request.js': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.request.js',
 '脚本/Script/Youtube/youtube.response.js': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.response.js',
 '脚本/Spotify/External_Lyrics_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/External_Lyrics_response.js',
 '脚本/Spotify/Spotify_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_remove_ads.js',
 '脚本/Spotify/Spotify_request.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_request.js',
 '脚本/Spotify/Spotify_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Spotify_response.js',
 '脚本/Spotify/Translate_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Spotify/Translate_response.js',
 '脚本/Stream-All/Moore/Stream-All.js': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Stream-All/Moore/Stream-All.js',
 '脚本/Taobao/Taobao_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Taobao/Taobao_remove_ads.js',
 '脚本/YouTube/YouTube_Subtitles_Translate/YouTube_Composite_Subtitles_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Composite_Subtitles_response.js',
 '脚本/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_Translate_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_Translate_response.js',
 '脚本/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_request.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_request.js',
 '脚本/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_response.js',
 '脚本/app/cmcc/cmcc.js': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/cmcc/cmcc.js',
 '脚本/app/unicom/unicom.js': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/unicom/unicom.js',
 '脚本/cron-sync-artifacts.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/cron-sync-artifacts.min.js',
 '脚本/main/dist/SiriLLM.account.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.account.js',
 '脚本/main/dist/SiriLLM.image.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.image.js',
 '脚本/main/dist/SiriLLM.panel.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.panel.js',
 '脚本/main/dist/SiriLLM.request.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.request.js',
 '脚本/main/dist/SiriLLM.web.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.web.js',
 '脚本/main/js/1.1.1.1.panel.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.panel.js',
 '脚本/main/js/1.1.1.1.request.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.request.js',
 '脚本/main/js/1.1.1.1.response.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.response.js',
 '脚本/master/box/chavy.boxjs.js': 'https://raw.githubusercontent.com/chavyleung/scripts/master/box/chavy.boxjs.js',
 '脚本/master/js/spotify-json.js': 'https://raw.githubusercontent.com/app2smile/rules/master/js/spotify-json.js',
 '脚本/master/js/spotify-proto.js': 'https://raw.githubusercontent.com/app2smile/rules/master/js/spotify-proto.js',
 '脚本/modules/interface-info/interface-info.js': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/interface-info/interface-info.js',
 '脚本/modules/network-info/net-lsp-x.js': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/network-info/net-lsp-x.js',
 '脚本/request.bundle.js': 'https://github.com/NSRingo/WeatherKit/releases/download/v4.0.0-beta5/request.bundle.js',
 '脚本/response.bundle.js': 'https://github.com/NSRingo/WeatherKit/releases/download/v4.0.0-beta5/response.bundle.js',
 '脚本/sub-store-0.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-0.min.js',
 '脚本/sub-store-1.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-1.min.js',
 '原作者Loon/unicom.lpx': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/unicom/unicom.lpx',
 '原作者Loon/cmcc.lpx': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/cmcc/cmcc.lpx',
 '模块/Spotify Premium.sgmodule': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/sgmodule/Spotify.sgmodule',
 '脚本/LinkPass888/Spotify-ads.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-ads.js',
 '脚本/LinkPass888/Spotify-home.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-home.js',
 '脚本/LinkPass888/Spotify-lyrics.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-lyrics.js',
 '脚本/LinkPass888/Spotify-proto.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-proto.js',
 '脚本/LinkPass888/Spotify-search.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-search.js',
 '规则/AIGC.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/AIGC.list',
 '规则/Apple.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Apple.list',
 '规则/Microsoft.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Microsoft.list',
 '规则/Telegram.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Telegram.list',
 '规则/Game.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Game.list',
 '规则/PayPal.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/PayPal.list',
 '规则/YouTube.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/YouTube.list',
 '规则/Netflix.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Netflix.list',
 '规则/Disney.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Disney.list',
 '规则/Spotify.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Spotify.list',
 '规则/TikTok.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/TikTok.list',
 '规则/BiliBili.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/BiliBili.list',
 '规则/ChinaMedia.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/ChinaMedia.list',
 '规则/GlobalMedia.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/GlobalMedia.list',
 '规则/Proxy.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Proxy.list',
 '规则/China.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/China.list',
 '规则/ChinaCIDR.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/ChinaCIDR.list',
 '规则/Google.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Google.list',
 '规则/ASN.China.list': 'https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/ruleset/ASN.China.list',
 '规则/Twitter.list': 'https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Surge/Twitter/Twitter.list',
}
base = pathlib.Path.home() / "workspace/proxy-rules/Surge/备份"
changed, failed = [], []
for rel, url in FILES.items():
    out = base / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    old = hashlib.sha256(out.read_bytes()).hexdigest() if out.exists() else None
    tmp = out.with_suffix(out.suffix + ".tmp")
    r = subprocess.run(["curl", "-sL", "--max-time", "40", "-o", str(tmp), "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    if r.stdout != "200" or not tmp.exists() or tmp.stat().st_size == 0:
        failed.append(f"{rel} HTTP {r.stdout}")
        tmp.unlink(missing_ok=True)
        continue
    new = hashlib.sha256(tmp.read_bytes()).hexdigest()
    if new != old:
        if out.exists():
            shutil.copy2(out, out.with_suffix(out.suffix + ".prev"))
        tmp.replace(out)
        changed.append(rel)
    else:
        tmp.unlink()

# --- MaYIHEI Loon 插件 -> Surge 模块转换（联通/移动） ---
import re
def convert_lpx(src, dst, name):
    text = src.read_text()
    meta = dict(re.findall(r'^#!(name|desc|author|icon)=(.*)$', text, re.M))
    scripts, mitm, seen = [], '', {}
    for line in text.splitlines():
        m = re.match(r'(request|response) if \$\{url\} ~= /(.+)/i then script\("([^"]+)"[^)]*\) with tag="([^"]+)"(.*)', line)
        if m:
            kind, pattern, url, tag, rest = m.groups()
            seen[tag] = seen.get(tag, 0) + 1
            sname = tag if seen[tag] == 1 else f"{tag}{seen[tag]}"
            rb = 'true' if 'requires_body=true' in rest else 'false'
            typ = 'http-request' if kind == 'request' else 'http-response'
            scripts.append(f"{sname} = type={typ}, pattern={pattern}, requires-body={rb}, max-size=0, script-path={url}")
            continue
        m = re.match(r'cron "([^"]+)" then script\("([^"]+)"[^)]*\) with tag="([^"]+)"(.*)', line)
        if m:
            cron, url, tag, rest = m.groups()
            timeout = re.search(r'timeout=(\d+)', rest)
            scripts.append(f'{tag} = type=cron, cronexp="{cron}", timeout={timeout.group(1) if timeout else 60}, wake-system=1, script-path={url}')
            continue
        if line.startswith('hostname ='):
            mitm = line.split('=', 1)[1].strip()
    out = [f"#!name={name}", f"#!desc={meta.get('desc','')}［根据原作者 MaYIHEI 的 Loon 插件转换制作，纯个人自用］", "#!category=Luna自制",
           f"#!author={meta.get('author','MaYIHEI')}（Loon 版转换）", f"#!icon={meta.get('icon','')}", "",
           "[Script]"] + scripts + ["", "[MITM]", f"hostname = %APPEND% {mitm}", ""]
    new = "\n".join(out)
    if dst.exists() and dst.read_text() == new:
        return False
    if dst.exists():
        shutil.copy2(dst, dst.with_suffix(dst.suffix + ".prev"))
    dst.write_text(new)
    return True

for lpx, mod, name, backup_name in [('原作者Loon/unicom.lpx', 'unicom.sgmodule', '中国联通', '中国联通.sgmodule'),
                       ('原作者Loon/cmcc.lpx', 'cmcc.sgmodule', '中国移动', '中国移动.sgmodule')]:
    src = base / lpx
    if src.exists() and convert_lpx(src, base.parent / 'Module' / mod, name):
        changed.append(f'Module/{mod}（转换）')
        # 同步一份到备份目录（备份保留中文名）
        shutil.copy2(base.parent / 'Module' / mod, base / '模块' / backup_name)

# --- 分类副本生成（英文文件名，内部中文名/分类不变） ---
# 备份模块文件名 -> (英文副本文件名, 分类)
CATEGORY_COPIES = {
 'Ali-DNS over QUIC.sgmodule': ('ali-dns-quic.sgmodule', '工具'),
 'BoxJs.sgmodule': ('boxjs.sgmodule', '工具'),
 'DNS防泄露.sgmodule': ('dns-leak-protect.sgmodule', '工具'),
 'Google重定向.sgmodule': ('google-redirect.sgmodule', '工具'),
 'HTTPDNS拦截器.sgmodule': ('httpdns-blocker.sgmodule', '工具'),
 'IPA工具箱助手.sgmodule': ('ipa-toolbox.sgmodule', '工具'),
 'Script-Hub.sgmodule': ('script-hub.sgmodule', '工具'),
 'Siri 大模型.sgmodule': ('siri-llm.sgmodule', '工具'),
 'Spotify Premium.sgmodule': ('spotify-premium.sgmodule', '去广告'),
 'Sub-Store.sgmodule': ('sub-store.sgmodule', '工具'),
 'Surge Pro.sgmodule': ('surge-pro.sgmodule', '工具'),
 'YouTube双语翻译.sgmodule': ('youtube-translate.sgmodule', '工具'),
 'Youtube (Music) Enhance.sgmodule': ('youtube-enhance.sgmodule', '去广告'),
 '☁️ Cloudflare_ 1️⃣ 1.1.1.1 with WARP.sgmodule': ('cloudflare-warp.sgmodule', '工具'),
 '京东去广告.sgmodule': ('jd-noads.sgmodule', '去广告'),
 '京东比价.sgmodule': ('jd-price-compare.sgmodule', '工具'),
 '代理链路检测.sgmodule': ('proxy-link-check.sgmodule', '工具'),
 '可莉广告过滤器.sgmodule': ('kelee-ad-filter.sgmodule', '去广告'),
 '哔哩哔哩去广告.sgmodule': ('bilibili-noads.sgmodule', '去广告'),
 '广告平台拦截器.sgmodule': ('ad-platform-blocker.sgmodule', '去广告'),
 '流媒体解锁检测.sgmodule': ('stream-unlock-check.sgmodule', '工具'),
 '淘宝去广告.sgmodule': ('taobao-noads.sgmodule', '去广告'),
 '滴滴出行去广告.sgmodule': ('didi-noads.sgmodule', '去广告'),
 '网络信息 𝕏.sgmodule': ('network-info.sgmodule', '工具'),
 '网络接口信息.sgmodule': ('interface-info.sgmodule', '工具'),
 '美颜相机去广告.sgmodule': ('meiyan-noads.sgmodule', '去广告'),
 '车来了去广告.sgmodule': ('chelaile-noads.sgmodule', '去广告'),
 '高德地图去广告.sgmodule': ('gaode-noads.sgmodule', '去广告'),
 '\uf8ff iRingo_ 🌤 \uf8ffWeatherKit.sgmodule': ('iringo-weatherkit.sgmodule', '工具'),
 '🍟 Fries_ 🌐 DNS enhanced.sgmodule': ('fries-dns.sgmodule', '工具'),
}
cat_dir = base.parent / 'modules'
cat_dir.mkdir(parents=True, exist_ok=True)
for src_name, (out_name, category) in CATEGORY_COPIES.items():
    src = base / '模块' / src_name
    if not src.exists():
        failed.append(f'分类副本源缺失 {src_name}')
        continue
    text = src.read_text(errors='ignore')
    if re.search(r'^#!category\s*=.*$', text, re.M):
        text = re.sub(r'^#!category\s*=.*$', f'#!category={category}', text, count=1, flags=re.M)
    else:
        text = re.sub(r'^(#!name\s*=.*)$', rf'\1\n#!category={category}', text, count=1, flags=re.M)
    dst = cat_dir / out_name
    if not dst.exists() or dst.read_text(errors='ignore') != text:
        dst.write_text(text)
        changed.append(f'modules/{out_name}（分类副本）')

print("CHANGED:", " ".join(changed) if changed else "none")
if failed:
    print("FAILED:", "; ".join(failed))
sys.exit(0)
