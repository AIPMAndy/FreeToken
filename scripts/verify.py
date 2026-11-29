#!/usr/bin/env python3
"""Fail-closed audit for FreeToken: evidence, static SEO, cards and README."""
from __future__ import annotations
import json, re, sys, pathlib, xml.etree.ElementTree as ET
from datetime import date
ROOT = pathlib.Path(__file__).resolve().parents[1]
ledger = json.loads((ROOT / "data/providers.json").read_text(encoding="utf-8"))
items = ledger["providers"]
html = (ROOT / "index.html").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
errors = []
def require(ok, message):
    if not ok: errors.append(message)
today = date.today()
require(8 <= len(items) <= 200, "resources out of expected range")
ids = [x["id"] for x in items]
require(len(set(ids)) == len(ids), "duplicate IDs")
require(bool(re.search(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$', ledger["updated"])), "invalid update date")
require(date.fromisoformat(ledger["updated"]) <= today, "future dated ledger")
for x in items:
    missing = set(("id","name","kind","region","quota","summary","steps","limits","source","portal","verified","checked","tags","model")) - set(x)
    require(not missing, f"{x.get('id')} missing: {sorted(missing)}")
    if missing: continue
    require(x["kind"] in ("free","trial","mixed","paid","check"), f"{x['id']}: unsupported kind")
    require(x["region"] in ("国内","海外","聚合","云服务"), f"{x['id']}: unsupported region")
    require(bool(re.fullmatch(r'[a-z][a-z0-9-]{1,40}',x["id"])), f"{x['id']}: invalid slug")
    require(x["portal"].startswith("https://") and x["source"].startswith("https://"),f"{x['id']}: URL must be HTTPS")
    require(x["name"] in readme, f"{x['id']}: missing in README")
    require(f'id="{x["id"]}"' in html, f"{x['id']}: missing HTML card")
    require(x["quota"].replace("&", "&amp;") in html, f"{x['id']}: HTML quota differs from ledger")
    require(x["quota"] in readme, f"{x['id']}: README quota differs from ledger")
    require(x["source"].replace("&", "&amp;") in html, f"{x['id']}: official source URL missing in HTML")
    if x["verified"]:
        require(bool(x["checked"]) and date.fromisoformat(x["checked"]) <= date.fromisoformat(ledger["updated"]) and date.fromisoformat(x["checked"]) <= today, f"{x['id']}: invalid verification date")
    else:
        require(x["checked"] is None, f"{x['id']}: unverified item must not claim checked date")
    if x.get("expires"):
        require(date.fromisoformat(x["expires"]) >= date.fromisoformat(x["checked"]), f"{x['id']}: expiry before verification")
    if x.get("apply_by"):
        require(date.fromisoformat(x["apply_by"]) >= date.fromisoformat(x["checked"]), f"{x['id']}: application closed before verification")
    if x["kind"] == "paid": require(x["verified"],f"{x['id']}: paid status without supporting official source")
ids_in_html = re.findall(r'<article class="resource" id="([^"]+)"', html)
require(ids_in_html == ids,"HTML cards must exactly match the dataset order")
require("FREETOKEN_CARDS_START" in html and "FREETOKEN_TABLE_START" in readme,"missing synchronization markers")
require("https://aipmandy.github.io/FreeToken/" in html and 'rel="canonical"' in html,"canonical missing")
require("https://metaver.vip/" in html and "AIPMAndy" in html,"contact missing")
require("Free 用户每月赠送积分为 0" in html, "HF updated policy missing")
require("qiniu/conatus-free" in html and "10 亿 Token" in html, "new official offers missing")
require("$0.10/月" not in html and "$0.10 / 月" not in html, "obsolete Hugging Face benefit still in HTML")
require("<div class=\"grid\" id=\"card-list\">0 额度" not in html, "JS string replacement damaged dollar amounts")
require("</div><p id=\"empty\" 计算额度" not in html, "JS string replacement damaged dollar amounts")
root = ET.fromstring(sitemap)
urls=[x.text for x in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
expected={"https://aipmandy.github.io/FreeToken/","https://aipmandy.github.io/FreeToken/ecosystem.html",*("https://aipmandy.github.io/FreeToken/guides/"+n+".html" for n in ("qwen-free-api","openrouter-free-api","huggingface-pricing","november-2026-free-offers","ai-benefits","video-generation-free"))}
require(set(urls)==expected,"sitemap coverage mismatch")
for u in urls:
    if u.endswith("/"): path=ROOT/"index.html"
    else:path=ROOT/u.split("/FreeToken/",1)[1]
    require(path.exists(),f"missing sitemap target: {u}")
for name in ("qwen-free-api","openrouter-free-api","huggingface-pricing","november-2026-free-offers","ai-benefits","video-generation-free"):
    guide=(ROOT/"guides"/(name+".html")).read_text(encoding="utf-8")
    require('rel="canonical"' in guide,f"guide {name} canonical missing")
    require("AIPMAndy" in guide,f"guide {name} contact missing")
    require("<main" in guide and "<h1>" in guide,f"guide {name} semantic tags missing")
for x in re.findall(r'<a[^>]*target="_blank"[^>]*>',html):
    require('rel="noopener noreferrer"' in x,"external _blank anchor missing noreferrer")
require("Sitemap: https://aipmandy.github.io/FreeToken/sitemap.xml" in (ROOT/"robots.txt").read_text(encoding="utf-8"), "robots sitemap missing")
# AI product benefits are intentionally separate from the API-only ledger.
benefits = json.loads((ROOT / "data/ai-benefits.json").read_text(encoding="utf-8"))
benefit_html = (ROOT / "guides/ai-benefits.html").read_text(encoding="utf-8")
benefit_ids = [x["id"] for x in benefits["entries"]]
require(len(benefit_ids) > 0 and len(set(benefit_ids)) == len(benefit_ids), "duplicate/empty benefit IDs")
require(re.findall(r'<article class="benefit" id="([^"]+)"', benefit_html) == benefit_ids, "benefit HTML order mismatch")
require("guides/ai-benefits.html" in html and "guides/ai-benefits.html" in readme, "benefit guide missing navigation")
require("guides/video-generation-free.html" in html and "guides/video-generation-free.html" in readme, "video generation guide missing navigation")
for b in benefits["entries"]:
    require(b["type"] in ("免费层","会员附赠","限时活动","账号待核","资格专享","已失效"), f"{b['id']}: benefit type")
    require(b["source"].startswith("https://") and b["portal"].startswith("https://"), f"{b['id']}: missing source/portal")
    require(date.fromisoformat(b["reviewed"]) <= today, f"{b['id']}: future review")
    require(b["quota"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;") in benefit_html, f"{b['id']}: benefit quota mismatch")
    require(b["source"].replace("&", "&amp;") in benefit_html, f"{b['id']}: benefit source missing")
    require(b["name"] in readme, f"{b['id']}: README benefit missing")
    require(bool(b["evidence"] and b["steps"] and b["limits"]), f"{b['id']}: missing benefit evidence or conditions")


# Video-generation allowances are separate from text/API token quotas.
video = json.loads((ROOT / "data/video-generation.json").read_text(encoding="utf-8"))
video_guide = (ROOT / "guides/video-generation-free.html").read_text(encoding="utf-8")
video_ids = [x["id"] for x in video["entries"]]
require(len(video_ids) >= 8 and len(set(video_ids)) == len(video_ids), "video-generation entries empty/duplicate")
require(date.fromisoformat(video["updated"]) <= today, "future-dated video-generation ledger")
for v in video["entries"]:
    required = ("id","name","access_type","quota_type","region","quota","use_case","steps","limits","portal","source","sources","verified","checked")
    missing = set(required) - set(v)
    require(not missing, f"{v.get('id')} video entry missing: {sorted(missing)}")
    if missing: continue
    require(bool(re.fullmatch(r"[a-z][a-z0-9-]{1,50}", v["id"])), f"{v['id']}: invalid video slug")
    require(v["portal"].startswith("https://") and v["source"].startswith("https://"), f"{v['id']}: invalid video URL")
    require(f'id="{v["id"]}"' in video_guide, f"{v['id']}: guide anchor missing")
    require(v["source"] in video_guide, f"{v['id']}: primary source missing from video guide")
    require(bool(v["sources"]) and all(u.startswith("https://") for u in v["sources"]), f"{v['id']}: invalid source list")
    require(v["checked"] <= video["updated"] and date.fromisoformat(v["checked"]) <= today, f"{v['id']}: invalid checked date")
require("AI 视频生成免费额度" in html and "data/video-generation.json" in html, "video generation homepage panel missing")
require("AI 视频生成免费额度" in readme and "data/video-generation.json" in readme, "video generation README section missing")

print(f"FreeToken audit: {len(items)} providers; {len(benefit_ids)} benefits; {len(video_ids)} video resources; {len(urls)} SEO URLs; {len(errors)} errors")
for err in errors: print("FAIL:",err)
sys.exit(1 if errors else 0)
