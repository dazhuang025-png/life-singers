#!/usr/bin/env python3
"""《生命的歌者》全量构建：首页第一版+唐·麦克林第四卡，阿勒塔19张专辑逐曲，
唐·麦克林纪念页/档案从线上镜像原样保留。"""
import json, os, re, shutil, html
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / "site"
BASE = "https://gezhe.ccwu.cc"
RESEARCH = Path.home() / "workspace/arleta/research"
MIRROR = Path("/tmp/live-mirror")
E = html.escape

albums = []
for f in sorted((RESEARCH / "albums").glob("*.json")):
    albums.append(json.loads(f.read_text(encoding="utf-8")))
albums.sort(key=lambda a: (a["year"], a["slug"]))
assert len(albums) == 19, f"albums={len(albums)}"
total_tracks = sum(len(a["tracks"]) for a in albums)
full_tracks = [(a, t) for a in albums for t in a["tracks"] if t.get("copyright") == "full"]
print(f"albums=19 tracks={total_tracks} full={len(full_tracks)}")

# ---------- 清空重建 site（保留 assets 原图源） ----------
old_assets = {}
for name in ("joan-diamonds-rust.jpg", "eleni-eternity.jpg"):
    p = SITE / "assets" / name
    if p.exists():
        old_assets[name] = p.read_bytes()
if SITE.exists():
    shutil.rmtree(SITE)
(SITE / "assets").mkdir(parents=True)
for name, data in old_assets.items():
    (SITE / "assets" / name).write_bytes(data)

# 唐·麦克林镜像原样
shutil.copytree(MIRROR / "don-mclean", SITE / "don-mclean")
for f in (MIRROR / "assets").glob("*"):
    shutil.copy(f, SITE / "assets" / f.name)

# 压缩过大的图片（部署单文件 base64 上限）
try:
    from PIL import Image
    for p in SITE.rglob("*.jpg"):
        if p.stat().st_size > 82000:
            im = Image.open(p).convert("RGB")
            im.thumbnail((900, 900))
            im.save(p, quality=78, optimize=True)
            print("compressed", p.relative_to(SITE), p.stat().st_size)
except ImportError:
    print("no PIL")

# ---------- 首页：第一版设计 + 第四卡 ----------
build_src = (ROOT / "build.py").read_text(encoding="utf-8")
# 复用 build.py 里的 CSS，补 don 卡片色（与线上一致）
css = re.search(r'CSS = """(.*?)"""', build_src, re.S).group(1).strip()
css = css.replace("--arleta:#5c6b3c}", "--arleta:#5c6b3c;--don:#31456e}")
css = css.replace(".card.arleta{border-top-color:var(--arleta)}",
                  ".card.arleta{border-top-color:var(--arleta)}.card.don{border-top-color:var(--don)}")
css = css.replace(".card.arleta .go{color:var(--arleta)}",
                  ".card.arleta .go{color:var(--arleta)}.card.don .go{color:var(--don)}")
(SITE / "style.css").write_text(css + "\n", encoding="utf-8")
(SITE / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="12" fill="#1e2b23"/>'
    '<text x="32" y="44" font-size="34" text-anchor="middle" fill="#f2ecdc" '
    'font-family="serif">歌</text></svg>\n', encoding="utf-8")

# 首页原样保留线上纪念版（Bolana 2026-12-12澄清：暂时保留，以后发话再改回第一版）
home = (MIRROR / "index.html").read_text(encoding="utf-8")
home = home.replace("19 张个人专辑 · 先从《茉莉花茶》听起",
                    f"19 张个人专辑 · {total_tracks} 首歌")
(SITE / "index.html").write_text(home, encoding="utf-8")

# ---------- 阿勒塔专区 ----------
AR = SITE / "arleta"
(AR / "assets").mkdir(parents=True)
shutil.copy(Path.home() / "workspace/arleta/site/arleta/assets/arleta-portrait.jpg",
            AR / "assets/arleta-portrait.jpg")
shutil.copy(Path.home() / "workspace/arleta/site/arleta/style.css", AR / "style.css")
# 专辑页附加样式
with open(AR / "style.css", "a", encoding="utf-8") as fh:
    fh.write("""
.album-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:22px;margin:26px 0}
.album-card{background:var(--paper);border:1px solid var(--line);border-radius:8px;overflow:hidden}
.album-card img{width:100%;aspect-ratio:1/1;object-fit:cover;display:block;background:#efe8d6}
.album-card .b{padding:12px 16px 16px}.album-card h3{margin:0 0 2px;font-size:16.5px;line-height:1.5}
.album-card .m{color:var(--muted);font-size:13.5px;margin:0}
.album-head{display:flex;gap:32px;flex-wrap:wrap;align-items:flex-start;margin:8px 0 6px}
.album-head img{width:300px;max-width:100%;border-radius:6px;box-shadow:0 6px 24px rgba(90,70,40,.18)}
.album-head .txt{flex:1;min-width:280px}
.full{background:#f3eedd;border-radius:6px;padding:14px 20px;margin:12px 0;color:#4c4436;line-height:2}
""")

FOOTER = """<footer><div class="wrap">
<div>站长：Bolana · 共创AI伙伴：木木</div>
<div><a href="/">生命的歌者</a> · <a href="https://joanbaez.cc.cd">琼·贝兹歌词档案</a> · <a href="https://eleni.ccwu.cc">艾莲妮·卡兰德若中文音乐档案</a> · <a href="/don-mclean/">唐·麦克林纪念特辑</a></div>
<div>联系站长 · <a href="mailto:18208136@qq.com">18208136@qq.com</a> · <a href="mailto:dazhuang025@gmail.com">dazhuang025@gmail.com</a> · 微信号：sardus</div>
<div>非盈利歌迷档案，与阿勒塔本人及其唱片公司无关。受版权保护的歌词不整首刊登，只做逐段中文大意与关键句，并链接到正规的原文页面；已经过了保护期的老歌，则有完整的中文翻译。</div>
</div></footer>"""

def page(title, desc, path, body, og_image="/arleta/assets/arleta-portrait.jpg"):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/arleta/style.css">
</head>
<body>
<header class="site"><div class="wrap">
<span class="brand">阿勒塔<small>Arleta · 中文音乐档案</small></span>
<nav><a href="/">生命的歌者</a><a href="/arleta/">她的故事</a><a href="/arleta/life/">生平</a><a href="/arleta/albums/">专辑</a></nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
{FOOTER}
</body>
</html>
"""

# 封面拷贝+压缩
for a in albums:
    cf = a.get("cover_file")
    if cf and (RESEARCH / "covers" / cf).exists():
        dst = AR / "assets" / cf
        shutil.copy(RESEARCH / "covers" / cf, dst)
        try:
            from PIL import Image
            im = Image.open(dst).convert("RGB")
            if im.width > 700:
                im.thumbnail((700, 700))
            im.save(dst, quality=80, optimize=True)
        except Exception as ex:
            print("cover compress fail", cf, ex)
    else:
        a["_no_cover"] = True
        print("NO COVER", a["slug"])

INTERNAL = ("待补", "uncertain", "复用", "条目", "标null", "曲目表", "未改", "父代理", "样板")
def clean_gap(t):
    gap = (t.get("gap") or "").strip()
    if not t.get("lyrics_url"):
        return "这首歌暂时没有找到可靠的原文歌词页面，所以这里只写中文大意，不放链接。"
    if gap and not any(k in gap for k in INTERNAL):
        return gap
    return None

def track_html(t):
    parts = [f'<article class="track" id="t{t["n"]}">']
    disc = f' · 第{t["disc"]}碟' if t.get("disc") and t["disc"] > 1 else ""
    parts.append(f'<h3>{t["n"]}. 《{E(t["chinese"])}》<span class="greek">{E(t["greek"])}</span></h3>')
    meta = []
    if t.get("translit"):
        meta.append(E(t["translit"]))
    if t.get("duration"):
        meta.append(E(str(t["duration"])))
    if disc:
        meta.append(disc.strip(" ·"))
    if meta:
        parts.append(f'<p class="meta">{" · ".join(meta)}</p>')
    if t.get("credits"):
        parts.append(f'<p class="meta">{E(t["credits"])}</p>')
    summary = t.get("summary") or []
    if isinstance(summary, str):
        summary = [summary]
    for s in summary:
        if s:
            if any(k in s for k in ("待补", "本次打开", "限流", "父代理", "多次检索")):
                s = "这首歌暂时没有找到可靠的歌词文本，所以这里不凭歌名猜测它的内容。"
            s = s.replace("曲目资料未能逐曲核实原词曲作者，仅见于1988年 Laura 合辑曲目表；Discogs 本专辑 LP 页则记 Written-By 为安德烈亚斯·哈齐阿波斯托卢。",
                          "这首歌的词曲作者说法不一，有资料记为安德烈亚斯·哈齐阿波斯托卢。")
            parts.append(f"<p>{E(s)}</p>")
    if t.get("copyright") == "full" and t.get("full_translation"):
        lines = t["full_translation"]
        if isinstance(lines, str):
            lines = lines.split("\n")
        body = "<br>\n".join(E(x) if x else "" for x in lines)
        parts.append(f'<div class="full"><strong>完整中文翻译</strong><br>{body}</div>')
    kl = t.get("key_lines") or []
    if kl and t.get("copyright") != "full":
        parts.append('<div class="key"><div><strong>关键句</strong></div>' +
                     "".join(f"<div>{E(x)}</div>" for x in kl) + "</div>")
    links = []
    if t.get("lyrics_url"):
        links.append(f'<a href="{E(t["lyrics_url"])}" rel="noopener" target="_blank">原文歌词 →</a>')
    if t.get("apple_cn_url"):
        links.append(f'<a href="{E(t["apple_cn_url"])}" rel="noopener" target="_blank">在中国区 Apple Music 听 →</a>')
    if links:
        parts.append(f'<p class="links">{" · ".join(links)}</p>')
    gap = clean_gap(t)
    if gap:
        parts.append(f'<p class="gap">{E(gap)}</p>')
    parts.append("</article>")
    return "\n".join(parts)

# 专辑页
for a in albums:
    d = AR / "albums" / a["slug"]
    d.mkdir(parents=True)
    cover = f'/arleta/assets/{a["cover_file"]}' if not a.get("_no_cover") else "/arleta/assets/arleta-portrait.jpg"
    n_full = sum(1 for t in a["tracks"] if t.get("copyright") == "full")
    intro = a.get("intro") or ""
    if isinstance(intro, list):
        intro = "\n".join(intro)
    intro_html = "".join(f"<p>{E(p)}</p>" for p in intro.split("\n") if p.strip())
    apple_line = ""
    if a.get("apple_cn_album_url"):
        apple_line = f'<p class="links"><a href="{E(a["apple_cn_album_url"])}" rel="noopener" target="_blank">在中国区 Apple Music 听这张专辑 →</a></p>'
    else:
        apple_line = '<p class="gap">中国区 Apple Music 暂时没有这张专辑，所以这里不放试听链接。</p>'
    body = f"""
<p class="sub"><a href="/arleta/albums/">← 阿勒塔全部专辑</a></p>
<div class="album-head">
<img src="{cover}" alt="阿勒塔《{E(a['chinese'])}》专辑封面">
<div class="txt">
<h1>《{E(a['chinese'])}》</h1>
<p class="sub"><span class="greek">{E(a['greek'])}</span> · {E(a.get('translit') or '')} · {a['year']} · {E(a.get('label') or '')}{(' · ' + E(a['catalog'])) if a.get('catalog') else ''}</p>
<p class="sub">{len(a['tracks'])} 首歌{('，其中 ' + str(n_full) + ' 首有完整中文翻译') if n_full else ''}。已经过了版权保护期的歌，这里有完整中文翻译；其余的歌给逐段中文大意、关键句，并附原文歌词链接。</p>
{apple_line}
</div></div>
{intro_html}
<h2>逐曲导聆</h2>
{chr(10).join(track_html(t) for t in a['tracks'])}
"""
    title = f"《{a['chinese']}》{a['greek']}（{a['year']}）· 阿勒塔逐曲中文导聆"
    desc = f"阿勒塔{a['year']}年专辑《{a['chinese']}》（{a['greek']}）{len(a['tracks'])}首歌逐曲中文大意与关键句" + (f"，{n_full}首完整中文翻译" if n_full else "") + "。"
    (d / "index.html").write_text(page(title, desc, f"/arleta/albums/{a['slug']}/", body, cover), encoding="utf-8")

# 专辑目录
cards = []
for a in albums:
    cover = f'/arleta/assets/{a["cover_file"]}' if not a.get("_no_cover") else "/arleta/assets/arleta-portrait.jpg"
    cards.append(f"""<article class="album-card">
<a href="/arleta/albums/{a['slug']}/"><img src="{cover}" alt="阿勒塔《{E(a['chinese'])}》专辑封面"></a>
<div class="b"><h3><a href="/arleta/albums/{a['slug']}/">《{E(a['chinese'])}》</a></h3>
<p class="m"><span class="greek">{E(a['greek'])}</span></p>
<p class="m">{a['year']} · {len(a['tracks'])} 首</p></div></article>""")
body = f"""
<h1>阿勒塔的专辑</h1>
<p class="lede">从1966年抱着吉他走进录音棚，到2018年的遗作，她一共留下19张个人专辑、{total_tracks}首歌。这里一张一张整理好：每首歌都有中文译名和逐段大意，已经过了版权保护期的{len(full_tracks)}首有完整中文翻译，其余的附关键句和原文歌词链接。</p>
<div class="album-grid">
{chr(10).join(cards)}
</div>
<p class="gap">另外她还参加过几张合作专辑，也出过精选集，这个档案先收她的个人专辑。中国区 Apple Music 暂时没有她的专辑，所以这里不放试听链接。</p>
"""
(AR / "albums" / "index.html").write_text(
    page("阿勒塔专辑目录 · 1966—2018",
         f"阿勒塔19张个人专辑、{total_tracks}首歌逐曲中文导聆，{len(full_tracks)}首完整中文翻译。",
         "/arleta/albums/", body), encoding="utf-8")

# 阿勒塔首页：沿用旧页正文，更新计数句
old_home = (Path.home() / "workspace/arleta/site/arleta/index.html").read_text(encoding="utf-8")
m = re.search(r"<main>.*?</main>", old_home, re.S)
inner = m.group(0)
inner = re.sub(r"^<main>|</main>$", "", inner)
inner = re.sub(r'^\s*<div class="wrap">', "", inner)
inner = re.sub(r"</div>\s*$", "", inner)
inner = inner.replace("https://example.com", BASE)
# 计数/入口更新（找不到就追加一段）
note = (f'<div class="card"><h2>19张专辑，{total_tracks}首歌</h2>'
        f'<p>她的个人专辑已经一张一张整理好：每首歌都有中文译名和逐段大意，'
        f'已经过了版权保护期的{len(full_tracks)}首有完整中文翻译，其余的附关键句和原文歌词链接。</p>'
        f'<p><a href="/arleta/albums/">去看全部专辑 →</a></p></div>')
if "19张专辑" not in inner:
    inner = inner + note
else:
    inner = inner.replace("</div>", note + "</div>", 1) if False else inner + note
(AR / "index.html").write_text(
    page("阿勒塔 Arleta · 中文音乐档案",
         f"希腊歌手阿勒塔的中文音乐档案：生平、19张个人专辑、{total_tracks}首歌逐曲中文导聆。",
         "/arleta/", inner), encoding="utf-8")

# 生平页原样移植（修 canonical 与导航）
life = (Path.home() / "workspace/arleta/site/arleta/life/index.html").read_text(encoding="utf-8")
life = life.replace("https://example.com", BASE)
life = life.replace('<nav><a href="/arleta/">她的故事</a>',
                    '<nav><a href="/">生命的歌者</a><a href="/arleta/">她的故事</a>')
(AR / "life").mkdir(exist_ok=True)
(AR / "life" / "index.html").write_text(life, encoding="utf-8")

# sitemap / robots
paths = ["/", "/arleta/", "/arleta/life/", "/arleta/albums/"] + \
        [f"/arleta/albums/{a['slug']}/" for a in albums] + \
        ["/don-mclean/", "/don-mclean/albums/"]
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in paths) + "</urlset>\n", encoding="utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
print(f"built pages={len(paths)} tracks={total_tracks} full={len(full_tracks)}")
for a, t in full_tracks:
    print("FULL", a["slug"], t["greek"], t["chinese"])
