#!/usr/bin/env python3
"""生成《生命的歌者》总站。用法: SITE_BASE=https://正式域名 python3 build.py
阿勒塔专区从 ~/workspace/arleta/site/arleta 整目录移植，保持 /arleta/ 路径。"""
import os, shutil, html
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / "site"
BASE = os.environ.get("SITE_BASE", "https://life-singers.vercel.app").rstrip("/")
ARLETA_SRC = Path.home() / "workspace/arleta/site/arleta"

# ---- 移植阿勒塔专区（每次从源头重拷，保证可重复构建）----
dst = SITE / "arleta"
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(ARLETA_SRC, dst)

for f in dst.rglob("*.html"):
    t = f.read_text(encoding="utf-8")
    t = t.replace("https://example.com", BASE)
    # 页眉导航加总站入口
    t = t.replace(
        '<nav><a href="/arleta/">她的故事</a>',
        '<nav><a href="/">生命的歌者</a><a href="/arleta/">她的故事</a>')
    # 页脚姐妹站行改为总站+姐妹站，并补联系方式
    t = t.replace(
        '<div>姐妹站：<a href="https://joanbaez.cc.cd">琼·贝兹歌词档案</a> · '
        '<a href="https://eleni.ccwu.cc">艾莲妮·卡兰德若中文音乐档案</a></div>',
        '<div><a href="/">生命的歌者</a> · '
        '<a href="https://joanbaez.cc.cd">琼·贝兹歌词档案</a> · '
        '<a href="https://eleni.ccwu.cc">艾莲妮·卡兰德若中文音乐档案</a></div>\n'
        '<div>联系站长 · <a href="mailto:18208136@qq.com">18208136@qq.com</a> · '
        '<a href="mailto:dazhuang025@gmail.com">dazhuang025@gmail.com</a> · 微信号：sardus</div>')
    f.write_text(t, encoding="utf-8")

CSS = """
:root{--bg:#f7f3e8;--paper:#fffdf7;--ink:#2b2b26;--muted:#7a7264;--pine:#1e2b23;--pine2:#2e4234;--line:#e3dac6;--joan:#b4552d;--eleni:#5b7183;--arleta:#5c6b3c}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif;line-height:1.85;font-size:17px}
a{color:var(--pine2);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1020px;margin:0 auto;padding:0 22px}
header.hero{background:var(--pine);color:#f2ecdc;padding:64px 0 52px}
header.hero .kicker{letter-spacing:.35em;font-size:13px;color:#b9c4ae;margin:0 0 14px}
header.hero h1{font-size:52px;margin:0 0 10px;font-weight:700;letter-spacing:.06em;line-height:1.2}
header.hero .sub{font-size:18px;color:#d8dfc9;margin:0 0 22px}
header.hero .lede{font-size:18px;line-height:1.95;max-width:760px;margin:0;color:#ece5d2}
main{padding:46px 0 20px}
h2{font-size:24px;margin:0 0 6px;color:var(--pine)}
.sec-sub{color:var(--muted);margin:0 0 26px;font-size:15.5px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:26px}
.card{background:var(--paper);border:1px solid var(--line);border-top:5px solid var(--pine2);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}
.card.joan{border-top-color:var(--joan)}.card.eleni{border-top-color:var(--eleni)}.card.arleta{border-top-color:var(--arleta)}
.card img{width:100%;aspect-ratio:1/1;object-fit:cover;display:block}
.card .body{padding:20px 24px 24px;display:flex;flex-direction:column;flex:1}
.card h3{margin:0 0 2px;font-size:23px}
.card .orig{color:var(--muted);font-size:14.5px;margin:0 0 10px}
.card p{margin:6px 0;font-size:16px}
.card .count{font-weight:700;color:var(--pine);margin-top:auto;padding-top:14px}
.card .go{display:inline-block;margin-top:10px;font-weight:700}
.card.joan .go{color:var(--joan)}.card.eleni .go{color:var(--eleni)}.card.arleta .go{color:var(--arleta)}
.about{margin:56px 0 10px;background:var(--paper);border:1px solid var(--line);border-radius:8px;padding:28px 32px}
.about p{margin:10px 0}
.quote{border-left:3px solid var(--arleta);padding:4px 0 4px 18px;margin:22px 0;font-size:19px;color:#4c4436}
footer{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 44px;color:var(--muted);font-size:14.5px;background:var(--paper)}
footer .wrap div{margin:5px 0}
@media(max-width:640px){header.hero h1{font-size:38px}header.hero{padding:44px 0 38px}}
"""

TITLE = "生命的歌者 · 柏拉那喜欢的歌者中文音乐档案"
DESC = "把喜欢的外国歌者介绍给中文听众：琼·贝兹41张专辑543首歌、艾莲妮·卡兰德若12张专辑239首、阿勒塔19张个人专辑，逐曲中文导聆。非盈利歌迷档案。"

home = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{BASE}/">
<meta property="og:image" content="{BASE}/assets/joan-diamonds-rust.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="hero"><div class="wrap">
<p class="kicker">中文音乐档案</p>
<h1>生命的歌者</h1>
<p class="sub">柏拉那喜欢的歌者 · 中文音乐档案</p>
<p class="lede">有些歌声陪了人一辈子，却因为语言，中文听众只能隔着一层雾听。这里把站长喜欢的外国歌者一位一位请进来：整理她们的专辑，一首一首把歌词的大意讲清楚，让听不懂原文的人，也能走进歌里。</p>
</div></header>
<main><div class="wrap">
<h2>三位歌者</h2>
<p class="sec-sub">她们彼此相连：阿勒塔当年被称作“希腊的琼·贝兹”，艾莲妮也是希腊人，站长写给琼的献歌，题目就来自艾莲妮的《永恒与一日》。</p>
<div class="cards">

<article class="card joan">
<a href="https://joanbaez.cc.cd"><img src="/assets/joan-diamonds-rust.jpg" alt="琼·贝兹《钻石与铁锈》专辑封面"></a>
<div class="body">
<h3>琼·贝兹</h3>
<p class="orig">Joan Baez · 美国</p>
<p>站长喜欢了很多年的人。她的歌里有抗议、有爱情、有老去，也有原谅。档案收齐她公开发表的专辑，每首歌都有中文大意与关键句，站长写给她85岁生日的献歌也在里面。</p>
<p class="count">41 张专辑 · 543 首歌</p>
<a class="go" href="https://joanbaez.cc.cd">去琼·贝兹歌词档案 →</a>
</div>
</article>

<article class="card eleni">
<a href="https://eleni.ccwu.cc"><img src="/assets/eleni-eternity.jpg" alt="艾莲妮·卡兰德若《永恒与一日》专辑封面"></a>
<div class="body">
<h3>艾莲妮·卡兰德若</h3>
<p class="orig">Eleni Karaindrou · 希腊</p>
<p>希腊作曲家，站长口中的“另一位女神”。她的音乐写流亡、海、母亲与挽歌，不依附于任何电影也站得住。档案逐曲导聆，还收了她的访谈和乐器图鉴。</p>
<p class="count">12 张专辑 · 239 首</p>
<a class="go" href="https://eleni.ccwu.cc">去艾莲妮·卡兰德若中文音乐档案 →</a>
</div>
</article>

<article class="card arleta">
<a href="/arleta/"><img src="/arleta/assets/arleta-portrait.jpg" alt="年轻的阿勒塔抱着吉他"></a>
<div class="body">
<h3>阿勒塔</h3>
<p class="orig">Arleta · Αρλέτα · 希腊</p>
<p>希腊“新浪潮”的声音，温柔、害羞，抱着一把吉他唱了一辈子。2021年站长在火车上偶然听见她，写下了中文世界为数不多的介绍；这个档案就是从那篇文章长出来的。</p>
<p class="count">19 张个人专辑 · 先从《茉莉花茶》听起</p>
<a class="go" href="/arleta/">走进阿勒塔的档案 →</a>
</div>
</article>

</div>

<section class="about">
<h2>这个站的来历</h2>
<p>站长柏拉那喜欢这些歌者很多年，常常听不懂她们在唱什么。早在2021年，他就以“那坡”的名字，在微信公众号“土地与歌”上写文章，把鲜为人知的外国歌手介绍给中国听众。后来有了 AI 伙伴木木帮忙，一篇文章慢慢长成了整座档案馆。</p>
<div class="quote">所有的声音都会消失，除非它能留在你心里。</div>
<p>这里是非盈利的歌迷档案，与歌者本人及其唱片公司无关。受版权保护的歌词不整首刊登，只做逐段中文大意与关键句，并链接到正规的原文页面；已经过了保护期的老歌，则有完整的中文翻译。</p>
</section>
</div></main>
<footer><div class="wrap">
<div>站长：柏拉那 · 共创AI伙伴：木木</div>
<div>联系站长 · <a href="mailto:18208136@qq.com">18208136@qq.com</a> · <a href="mailto:dazhuang025@gmail.com">dazhuang025@gmail.com</a> · 微信号：sardus</div>
<div>非盈利歌迷档案，与歌者本人及其唱片公司无关。</div>
</div></footer>
</body>
</html>
"""

(SITE / "index.html").write_text(home, encoding="utf-8")
(SITE / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
(SITE / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="12" fill="#1e2b23"/>'
    '<text x="32" y="44" font-size="34" text-anchor="middle" fill="#f2ecdc" '
    'font-family="serif">歌</text></svg>\n', encoding="utf-8")

paths = ["/", "/arleta/", "/arleta/life/", "/arleta/albums/",
         "/arleta/albums/tsai-giasemiou/"]
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in paths)
           + "</urlset>\n")
(SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
(SITE / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")

print(f"built {SITE} base={BASE} pages={len(paths)}")
