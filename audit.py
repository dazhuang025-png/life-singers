#!/usr/bin/env python3
"""审计 life-singers/site：内链、图片、计数、文案、SEO 标签、sitemap。"""
import re, sys
from pathlib import Path
from html.parser import HTMLParser

SITE = Path(__file__).parent / "site"
BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else None
pages = sorted(SITE.rglob("*.html"))
errors, warnings = [], []
externals = set()

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for a in ("href", "src"):
            if d.get(a):
                self.refs.append(d[a])

def resolve(ref):
    p = ref.split("#")[0].split("?")[0]
    if p.endswith("/"):
        return SITE / p.strip("/") / "index.html"
    return SITE / p.strip("/")

for f in pages:
    rel = "/" + str(f.relative_to(SITE))
    t = f.read_text(encoding="utf-8")
    parser = P(); parser.feed(t)
    for ref in parser.refs:
        if ref.startswith(("mailto:", "#")):
            continue
        if ref.startswith("http"):
            externals.add(ref)
            if BASE and ref.startswith(BASE):
                if not resolve(ref[len(BASE):] or "/").exists():
                    errors.append(f"{rel} 自站绝对链接死链 {ref}")
            continue
        if ref.startswith("/") and not resolve(ref).exists():
            errors.append(f"{rel} 内链死链 {ref}")
    for tag in ("<title>", 'name="description"', 'rel="canonical"',
                'property="og:title"', 'property="og:image"'):
        if tag not in t:
            errors.append(f"{rel} 缺 {tag}")
    if "example.com" in t:
        errors.append(f"{rel} 残留占位域名 example.com")
    if BASE and f'href="{BASE}' not in t:
        warnings.append(f"{rel} canonical 非 {BASE}")

all_text = "\n".join(f.read_text(encoding="utf-8") for f in pages)
for bad in ("十大", "样板批", "打开就能看", "预先做好", "占位", "TODO", "lorem"):
    if bad in all_text:
        errors.append(f"公开文案含禁用词：{bad}")
for need in ("生命的歌者", "站长：Bolana · 共创AI伙伴：木木",
             "18208136@qq.com", "dazhuang025@gmail.com", "微信号：sardus",
             "41 张专辑", "543 首", "12 张专辑", "239 首", "19 张个人专辑"):
    if need not in all_text:
        errors.append(f"缺文案/计数：{need}")

album = (SITE / "arleta/albums/tsai-giasemiou/index.html").read_text(encoding="utf-8")
tracks = album.count('class="track"')
print(f"《茉莉花茶》曲目卡: {tracks}")
if tracks != 10:
    errors.append(f"曲目卡应为10，实为{tracks}")

sm = (SITE / "sitemap.xml").read_text(encoding="utf-8")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
print(f"sitemap URL: {len(locs)}")
for loc in locs:
    if BASE and not loc.startswith(BASE):
        errors.append(f"sitemap 非正式域名 {loc}")
    path = re.sub(r"^https?://[^/]+", "", loc)
    if not resolve(path).exists():
        errors.append(f"sitemap 指向不存在页面 {loc}")
robots = (SITE / "robots.txt").read_text(encoding="utf-8")
if BASE and f"Sitemap: {BASE}/sitemap.xml" not in robots:
    errors.append("robots.txt sitemap 地址不对")

imgs = sorted(SITE.rglob("*.jpg")) + sorted(SITE.rglob("*.svg"))
print(f"页面: {len(pages)}  图片: {len(imgs)}  外链: {len(externals)}")
for e in sorted(externals):
    print("EXT", e)
for w in warnings:
    print("WARN", w)
for e in errors:
    print("ERROR", e)
print("AUDIT", "FAIL" if errors else "PASS")
sys.exit(1 if errors else 0)
