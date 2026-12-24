#!/usr/bin/env python3
"""Weekly sync: Surge module/script backup sources. On change, keep previous version as <file>.prev (one generation)."""
import subprocess, pathlib, hashlib, sys, shutil
FILES = {
 'modules/boxjs.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/BoxJs.sgmodule',
 'modules/dns-leak-protect.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/DNS%E9%98%B2%E6%B3%84%E9%9C%B2.sgmodule',
 'modules/httpdns-blocker.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/HTTPDNS%E6%8B%A6%E6%88%AA%E5%99%A8.sgmodule',
 'modules/ipa-toolbox.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/IPA%E5%B7%A5%E5%85%B7%E7%AE%B1%E5%8A%A9%E6%89%8B.sgmodule',
 'modules/script-hub.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Script-Hub.sgmodule',
 'modules/siri-llm.sgmodule': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/Siri.LLM.sgmodule',
 'modules/sub-store.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/Sub-Store.sgmodule',
 'modules/surge-pro.sgmodule': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Surge-Pro/Moore/SurgePro.sgmodule',
 'modules/youtube-translate.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/YouTube%E5%8F%8C%E8%AF%AD%E7%BF%BB%E8%AF%91.sgmodule',
 'modules/youtube-enhance.sgmodule': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/YouTube.Enhance.sgmodule',
 'modules/jd-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BA%AC%E4%B8%9C%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/jd-price-compare.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BA%AC%E4%B8%9C%E6%AF%94%E4%BB%B7.sgmodule',
 'modules/proxy-link-check.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E4%BB%A3%E7%90%86%E9%93%BE%E8%B7%AF%E6%A3%80%E6%B5%8B.sgmodule',
 'modules/kelee-ad-filter.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E5%8F%AF%E8%8E%89%E5%B9%BF%E5%91%8A%E8%BF%87%E6%BB%A4%E5%99%A8.sgmodule',
 'modules/bilibili-noads.sgmodule': 'https://raw.githubusercontent.com/kokoryh/Sparkle/refs/heads/master/release/surge/module/bilibili.sgmodule',
 'modules/ad-platform-blocker.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E5%B9%BF%E5%91%8A%E5%B9%B3%E5%8F%B0%E6%8B%A6%E6%88%AA%E5%99%A8.sgmodule',
 'modules/stream-unlock-check.sgmodule': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Stream-All/Moore/Stream-All.sgmodule',
 'modules/taobao-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E6%B7%98%E5%AE%9D%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/didi-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E6%BB%B4%E6%BB%B4%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/network-info.sgmodule': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/network-info/net-lsp-x.sgmodule',
 'modules/interface-info.sgmodule': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/interface-info/interface-info.sgmodule',
 'modules/meiyan-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E7%BE%8E%E9%A2%9C%E7%9B%B8%E6%9C%BA%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/chelaile-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E8%BD%A6%E6%9D%A5%E4%BA%86%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/gaode-noads.sgmodule': 'https://raw.githubusercontent.com/deanxizian/loon_to_surge/main/Surge/%E9%AB%98%E5%BE%B7%E5%9C%B0%E5%9B%BE%E5%8E%BB%E5%B9%BF%E5%91%8A.sgmodule',
 'modules/iringo-weatherkit.sgmodule': 'https://github.com/NSRingo/WeatherKit/releases/download/v4.0.0-beta5/iRingo.WeatherKit.sgmodule',
 'modules/fries-dns.sgmodule': 'https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/sgmodule/DNS.sgmodule',
 'modules/cloudflare-warp.sgmodule': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/modules/Cloudflare.1.1.1.1.sgmodule',
 'scripts/Bilibili/Bilibili_json_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_json_kokoryh.js',
 'scripts/Bilibili/Bilibili_proto_request_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_request_kokoryh.js',
 'scripts/Bilibili/Bilibili_proto_response_kokoryh.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Bilibili/Bilibili_proto_response_kokoryh.js',
 'scripts/Chelaile/Chelaile_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Chelaile/Chelaile_remove_ads.js',
 'scripts/IPATool/AppStoreAPI.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/AppStoreAPI.js',
 'scripts/IPATool/Installer.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/IPATool/Installer.js',
 'scripts/JD/JD_Price.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_Price.js',
 'scripts/JD/JD_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/JD/JD_remove_ads.js',
 'scripts/MeituMYXJ/MeituMYXJ_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/MeituMYXJ/MeituMYXJ_remove_ads.js',
 'scripts/NodeLinkCheck/NodeLinkCheck.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/NodeLinkCheck/NodeLinkCheck.js',
 'scripts/Script-Hub/main/Rewrite-Parser.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/Rewrite-Parser.js',
 'scripts/Script-Hub/main/rule-parser.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/rule-parser.js',
 'scripts/Script-Hub/main/script-converter.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-converter.js',
 'scripts/Script-Hub/main/script-hub.js': 'https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/script-hub.js',
 'scripts/Script/Youtube/youtube.request.js': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.request.js',
 'scripts/Script/Youtube/youtube.response.js': 'https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.response.js',
 'scripts/Stream-All/Moore/Stream-All.js': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Panel/Stream-All/Moore/Stream-All.js',
 'scripts/Taobao/Taobao_remove_ads.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/Taobao/Taobao_remove_ads.js',
 'scripts/YouTube/YouTube_Subtitles_Translate/YouTube_Composite_Subtitles_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Composite_Subtitles_response.js',
 'scripts/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_Translate_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_Translate_response.js',
 'scripts/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_request.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_request.js',
 'scripts/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_response.js': 'https://raw.githubusercontent.com/Tempoit/loon-kelee-archive/main/resources/Resource/JavaScript/YouTube/YouTube_Subtitles_Translate/YouTube_Subtitles_response.js',
 'scripts/app/cmcc/cmcc.js': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/cmcc/cmcc.js',
 'scripts/app/unicom/unicom.js': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/app/unicom/unicom.js',
 'scripts/cron-sync-artifacts.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/cron-sync-artifacts.min.js',
 'scripts/main/dist/SiriLLM.account.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.account.js',
 'scripts/main/dist/SiriLLM.image.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.image.js',
 'scripts/main/dist/SiriLLM.panel.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.panel.js',
 'scripts/main/dist/SiriLLM.request.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.request.js',
 'scripts/main/dist/SiriLLM.web.js': 'https://raw.githubusercontent.com/SirilLM/siri-llm/main/dist/SiriLLM.web.js',
 'scripts/main/js/1.1.1.1.panel.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.panel.js',
 'scripts/main/js/1.1.1.1.request.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.request.js',
 'scripts/main/js/1.1.1.1.response.js': 'https://raw.githubusercontent.com/VirgilClyne/Cloudflare/main/js/1.1.1.1.response.js',
 'scripts/master/box/chavy.boxjs.js': 'https://raw.githubusercontent.com/chavyleung/scripts/master/box/chavy.boxjs.js',
 'scripts/modules/interface-info/interface-info.js': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/interface-info/interface-info.js',
 'scripts/modules/network-info/net-lsp-x.js': 'https://raw.githubusercontent.com/xream/scripts/main/surge/modules/network-info/net-lsp-x.js',
 'scripts/request.bundle.js': 'https://github.com/NSRingo/WeatherKit/releases/download/v4.0.0-beta5/request.bundle.js',
 'scripts/response.bundle.js': 'https://github.com/NSRingo/WeatherKit/releases/download/v4.0.0-beta5/response.bundle.js',
 'scripts/sub-store-0.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-0.min.js',
 'scripts/sub-store-1.min.js': 'https://github.com/sub-store-org/Sub-Store/releases/latest/download/sub-store-1.min.js',
 'loon-original/unicom.lpx': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/unicom/unicom.lpx',
 'loon-original/cmcc.lpx': 'https://raw.githubusercontent.com/MaYIHEI/paperclip/refs/heads/main/loon/cmcc/cmcc.lpx',
 'modules/spotify-premium.sgmodule': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/sgmodule/Spotify.sgmodule',
 'scripts/LinkPass888/Spotify-ads.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-ads.js',
 'scripts/LinkPass888/Spotify-home.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-home.js',
 'scripts/LinkPass888/Spotify-lyrics.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-lyrics.js',
 'scripts/LinkPass888/Spotify-proto.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-proto.js',
 'scripts/LinkPass888/Spotify-search.js': 'https://raw.githubusercontent.com/LinkPass888/Surge/main/js/Spotify-search.js',
 'rules/AIGC.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/AIGC.list',
 'rules/Apple.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Apple.list',
 'rules/Microsoft.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Microsoft.list',
 'rules/Telegram.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Telegram.list',
 'rules/Game.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Game.list',
 'rules/PayPal.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/PayPal.list',
 'rules/YouTube.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/YouTube.list',
 'rules/Netflix.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Netflix.list',
 'rules/Disney.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Disney.list',
 'rules/Spotify.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Spotify.list',
 'rules/TikTok.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/TikTok.list',
 'rules/BiliBili.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/BiliBili.list',
 'rules/ChinaMedia.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/ChinaMedia.list',
 'rules/GlobalMedia.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/GlobalMedia.list',
 'rules/Proxy.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Proxy.list',
 'rules/China.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/China.list',
 'rules/ChinaCIDR.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/ChinaCIDR.list',
 'rules/Google.list': 'https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules/Google.list',
 'rules/ASN.China.list': 'https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/ruleset/ASN.China.list',
 'rules/Twitter.list': 'https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Surge/Twitter/Twitter.list',
 'rules/SKK-Reject-DomainSet.conf': 'https://ruleset.skk.moe/List/domainset/reject.conf',
 'rules/SKK-Reject.conf': 'https://ruleset.skk.moe/List/non_ip/reject.conf',
}
base = pathlib.Path.home() / "workspace/proxy-rules/Surge/backup"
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
    out = [f"#!name={name}", f"#!desc={meta.get('desc','')}［根据原作者 MaYIHEI 的 Loon 插件转换制作，纯个人自用］（{__import__('datetime').date.today().isoformat()} 更新）", "#!category=Luna自制",
           f"#!author={meta.get('author','MaYIHEI')}（Loon 版转换）", f"#!icon={meta.get('icon','')}", "",
           "[Script]"] + scripts + ["", "[MITM]", f"hostname = %APPEND% {mitm}", ""]
    new = "\n".join(out)
    if dst.exists() and dst.read_text() == new:
        return False
    if dst.exists():
        shutil.copy2(dst, dst.with_suffix(dst.suffix + ".prev"))
    dst.write_text(new)
    return True

for lpx, mod, name, backup_name in [('loon-original/unicom.lpx', 'unicom.sgmodule', '中国联通', 'unicom.sgmodule'),
                       ('loon-original/cmcc.lpx', 'cmcc.sgmodule', '中国移动', 'cmcc.sgmodule')]:
    src = base / lpx
    if src.exists() and convert_lpx(src, base.parent / 'Module' / mod, name):
        changed.append(f'Module/{mod}（转换）')
        # 同步一份到备份目录（备份同英文名）
        shutil.copy2(base.parent / 'Module' / mod, base / 'modules' / backup_name)

# --- 分类副本生成（英文文件名，内部中文名/分类不变） ---
# 备份模块文件名 -> (英文副本文件名, 分类)
CATEGORY_COPIES = {
 'ali-dns-quic.sgmodule': ('ali-dns-quic.sgmodule', '工具'),
 'boxjs.sgmodule': ('boxjs.sgmodule', '工具'),
 'dns-leak-protect.sgmodule': ('dns-leak-protect.sgmodule', '工具'),
 'google-redirect.sgmodule': ('google-redirect.sgmodule', '工具'),
 'httpdns-blocker.sgmodule': ('httpdns-blocker.sgmodule', '工具'),
 'ipa-toolbox.sgmodule': ('ipa-toolbox.sgmodule', '工具'),
 'script-hub.sgmodule': ('script-hub.sgmodule', '工具'),
 'siri-llm.sgmodule': ('siri-llm.sgmodule', '工具'),
 'spotify-premium.sgmodule': ('spotify-premium.sgmodule', '去广告'),
 'sub-store.sgmodule': ('sub-store.sgmodule', '工具'),
 'surge-pro.sgmodule': ('surge-pro.sgmodule', '工具'),
 'youtube-translate.sgmodule': ('youtube-translate.sgmodule', '工具'),
 'youtube-enhance.sgmodule': ('youtube-enhance.sgmodule', '去广告'),
 'cloudflare-warp.sgmodule': ('cloudflare-warp.sgmodule', '工具'),
 'jd-noads.sgmodule': ('jd-noads.sgmodule', '去广告'),
 'jd-price-compare.sgmodule': ('jd-price-compare.sgmodule', '工具'),
 'proxy-link-check.sgmodule': ('proxy-link-check.sgmodule', '工具'),
 'kelee-ad-filter.sgmodule': ('kelee-ad-filter.sgmodule', '去广告'),
 'bilibili-noads.sgmodule': ('bilibili-noads.sgmodule', '去广告'),
 'ad-platform-blocker.sgmodule': ('ad-platform-blocker.sgmodule', '去广告'),
 'stream-unlock-check.sgmodule': ('stream-unlock-check.sgmodule', '工具'),
 'taobao-noads.sgmodule': ('taobao-noads.sgmodule', '去广告'),
 'didi-noads.sgmodule': ('didi-noads.sgmodule', '去广告'),
 'network-info.sgmodule': ('network-info.sgmodule', '工具'),
 'interface-info.sgmodule': ('interface-info.sgmodule', '工具'),
 'meiyan-noads.sgmodule': ('meiyan-noads.sgmodule', '去广告'),
 'chelaile-noads.sgmodule': ('chelaile-noads.sgmodule', '去广告'),
 'gaode-noads.sgmodule': ('gaode-noads.sgmodule', '去广告'),
 'iringo-weatherkit.sgmodule': ('iringo-weatherkit.sgmodule', '工具'),
 'fries-dns.sgmodule': ('fries-dns.sgmodule', '工具'),
}
cat_dir = base.parent / 'modules'
cat_dir.mkdir(parents=True, exist_ok=True)
for src_name, (out_name, category) in CATEGORY_COPIES.items():
    src = base / 'modules' / src_name
    if not src.exists():
        failed.append(f'分类副本源缺失 {src_name}')
        continue
    text = src.read_text(errors='ignore')
    if src_name == 'ad-platform-blocker.sgmodule':
        # getui 是奔驰 App 个推推送通道，用户 2026-12-23 要求放行，同步时剔除拦截行
        text = re.sub(r'^DOMAIN-SUFFIX,getui\.(com|net),REJECT.*\n', '', text, flags=re.M)
    if src_name == 'bilibili-noads.sgmodule':
        # Sparkle 原版克隆（2026-12-24）：补 PCDN 掐干净规则治刷视频卡第一下，空降助手默认关
        text = text.replace('空降助手:bilibili.airborne', '空降助手:#')
        text = text.replace('空降助手: 默认开启，配置为"#"时关闭', '空降助手: 默认关闭（咱们克隆版），填 bilibili.airborne 开启，配置为"#"时关闭')
        if 'proxy-tf-all-ws.bilivideo.com' not in text:
            text = text.replace('[Rule]\n', '[Rule]\nDOMAIN,proxy-tf-all-ws.bilivideo.com,REJECT,pre-matching\nDOMAIN-SUFFIX,nexusedgeio.com,REJECT,pre-matching\n', 1)
        # tracker 协商改 Map Local 空响应，停掉 stun 改写空转
        text = re.sub(r'^http-response-jq .*pd-proxy.*\n', '', text, flags=re.M)
        if 'pd-proxy/tracker' not in text:
            text = text.replace('[Map Local]\n', '[Map Local]\n^https:\\/\\/api\\.bilibili\\.com\\/x\\/pd-proxy\\/tracker\\? header="content-type: application/json" data-type=text data="{\\"code\\":0,\\"message\\":\\"OK\\",\\"ttl\\":1,\\"data\\":{}}"\n', 1)
        if '#!author=' not in text:
            text = re.sub(r'^(#!name=.*)$', r'\1\n#!author=kokoryh[https://github.com/kokoryh]\n#!icon=https://raw.githubusercontent.com/luestr/IconResource/main/App_icon/120px/Bilibili.png', text, count=1, flags=re.M)
    # desc 末尾加跟随上游的更新时间：源内容变化才刷新日期
    import hashlib, json as _json, datetime as _dt
    _dates_file = cat_dir / '.upstream-dates.json'
    _dates = _json.loads(_dates_file.read_text()) if _dates_file.exists() else {}
    _hash = hashlib.sha256(text.encode()).hexdigest()
    _rec = _dates.get(src_name, {})
    if _rec.get('hash') != _hash:
        _date = _dt.date.fromtimestamp(src.stat().st_mtime).isoformat() if not _rec else _dt.date.today().isoformat()
        _dates[src_name] = {'hash': _hash, 'date': _date}
        _dates_file.write_text(_json.dumps(_dates, ensure_ascii=False, indent=1))
    else:
        _date = _rec['date']
    # 描述口径：原作者原文 + 咱们补充说明 + 同步更新时间
    _notes = {'youtube-enhance.sgmodule': '。去除 YouTube / YouTube Music 广告，支持字幕翻译与底栏按钮精简。', 'bilibili-noads.sgmodule': '。克隆自 kokoryh/Sparkle 原版，优化CDN＋屏蔽P2P，咱们补 PCDN 屏蔽治刷视频卡第一下，空降助手默认关闭。'}
    _m = re.search(r'^#!desc\s*=(.*)$', text, re.M)
    if _m and '更新）' not in _m.group(0):
        _note = _notes.get(src_name, '')
        text = re.sub(r'^(#!desc\s*=.*)$', rf'\1{_note}（{_date} 更新）', text, count=1, flags=re.M)
    _argdesc = {'proxy-link-check.sgmodule': 'Policy 填要检测的策略组名称，默认 PROXY', 'youtube-translate.sgmodule': 'Type: [Official, Translate] 官方字幕/翻译字幕；AutoCC/ShowOnly: [true, false]；Position: [Forward, Reverse] 字幕顺序'}
    if src_name in _argdesc and '#!arguments-desc' not in text:
        text = re.sub(r'^(#!arguments=.*)$', rf'\1\n#!arguments-desc={_argdesc[src_name]}', text, count=1, flags=re.M)
    if re.search(r'^#!category\s*=.*$', text, re.M):
        text = re.sub(r'^#!category\s*=.*$', f'#!category={category}', text, count=1, flags=re.M)
    else:
        text = re.sub(r'^(#!name\s*=.*)$', rf'\1\n#!category={category}', text, count=1, flags=re.M)
    dst = cat_dir / out_name
    if not dst.exists() or dst.read_text(errors='ignore') != text:
        dst.write_text(text)
        changed.append(f'modules/{out_name}（分类副本）')

# 镜像在用规则集到 Surge/Rule/（克隆版随上游更新；Telegram 用咱们克隆版、AIGC 已被 AI.list 替代，不镜像）
_rule_dir = base.parent / "Rule"
_rule_dir.mkdir(exist_ok=True)
for _f in sorted((base / "rules").glob("*")):
    if _f.suffix not in (".list", ".conf") or _f.name in ("Telegram.list", "AIGC.list"):
        continue
    _dst = _rule_dir / _f.name
    if not _dst.exists() or _dst.read_bytes() != _f.read_bytes():
        _dst.write_bytes(_f.read_bytes())
        changed.append(f"Rule/{_f.name}（克隆镜像）")

print("CHANGED:", " ".join(changed) if changed else "none")
if failed:
    print("FAILED:", "; ".join(failed))
sys.exit(0)
