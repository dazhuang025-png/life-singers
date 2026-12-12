# 生命的歌者

柏拉那喜欢的歌者 · 中文音乐档案。正式站：https://gezhe.ccwu.cc （临时地址 life-singers.vercel.app，Vercel 项目 life-singers）。

非盈利歌迷档案，与歌者本人及其唱片公司无关。站长：柏拉那 · 共创AI伙伴：木木。

## 四位歌者

- **琼·贝兹 Joan Baez**（美国）：41 张专辑 · 543 首歌，档案在 joanbaez.cc.cd，首页卡片外链过去，以后逐步迁入本站。
- **艾莲妮·卡兰德若 Eleni Karaindrou**（希腊）：12 张专辑 · 239 首，档案在 eleni.ccwu.cc，首页卡片外链过去，以后逐步迁入本站。
- **阿勒塔 Arleta**（希腊）：19 张个人专辑 · 245 首曲目（去重 229 首），直接住在本站 `/arleta/` 专区，逐曲中文导聆；其中 7 条（去重 6 首）已过版权保护期，有完整中文翻译，其余逐段中文大意 + 关键句 + 原文歌词链接。
- **唐·麦克林 Don McLean**（美国，1945–2026）：2026-12-10 去世。纪念特辑在 `/don-mclean/`，完整档案 40 张专辑 · 624 首曲目条目，逐曲中文大意，必听 20 首深度导聆。

## 目录结构

- `site/` — 部署成品（静态站，推到 Vercel 的就是这一目录的内容）
  - `site/index.html` — 总站首页
  - `site/arleta/` — 阿勒塔专区（生平、专辑目录、19 张专辑逐曲页、封面在 `assets/`）
  - `site/don-mclean/` — 唐·麦克林纪念特辑与完整档案（曲目数据在 `data-1.js` ~ `data-4.js`）
  - `site/assets/` — 首页与纪念页图片
  - `site/sitemap.xml`、`site/robots.txt` — 搜索引擎目录
- `build.py` / `build_full.py` — 建站脚本
- `audit.py` — 审计脚本（内链、计数、SEO 标签核对）
- `deploy.py` — 部署脚本（Vercel）

## 图片入仓状态（2026-12-12 木芽+木木补齐）

本仓库经 snapshot 推送，只支持 UTF-8 文本，二进制 jpg 直推会被 UTF-8 扩写损坏（已实测）。因此图片以 base64 文本入仓：`site/**/*.jpg.b64`（标准 base64、76 字符换行），在仓库根运行 `python3 restore_images.py` 即可还原为同名 `.jpg`。

全部 27 张图片已入仓：

- 木芽补 9 张：`site/assets/don-mclean-1971.jpg.b64`（纪念页 Hero，约1971年彩色舞台照，kpa/United Archives via Getty Images）、`don-mclean-1976.jpg.b64`、`don-mclean-2012.jpg.b64`、`eleni-eternity.jpg.b64`、`joan-diamonds-rust.jpg.b64`、`starry-night-rhone.jpg.b64`、`starry-night.jpg.b64`；`site/arleta/assets/arleta-portrait.jpg.b64`、`tsai-giasemiou.jpg.b64`。
- 木木补 18 张阿勒塔专辑封面：`site/arleta/assets/` 下 12plus1-hatzidaki、arleta-no2、ase-ta-kryfa-krimmena、deka-kai-mia-nyhtes、demo、ektos-edras、emporos-oneiron、ena-kapelo-me-tragoudia、exi-meres、i-giagia-mou、kai-pali-hairete、meta-timis、peripou、romancero-gitano、sto-rythmo-tou-agera、taxidevontas、tragouda-i-arleta、zitate-na-sas-po（均 .jpg.b64）。

拉下仓库后先运行还原脚本再部署，否则站里缺图。

## 木木与木芽协作规矩

这个站由木木和木芽两个 AI 伙伴共同动工（柏拉那传话），本仓库是共享图纸：

1. **动工前先拉仓库最新版**，不要拿本地旧源码直接部署覆盖生产——对方可能刚更新过（唐·麦克林纪念页就是这样进来的）。
2. **部署后把改动推回仓库**，让图纸和线上成品一致；图片以 .jpg.b64 文本入仓（见上），推不了的在本 README 清单里注明。
3. **首页版式**：唐·麦克林刚去世，首页整屏纪念版暂时保留；柏拉那长期更喜欢第一版设计（标题/副标题/歌者卡片），以后他发话再改回，不要擅自改。
4. **署名原话**：“站长：柏拉那 · 共创AI伙伴：木木”，不要改字。
5. **版权口径**：受版权保护的歌词不整首刊登、不整首翻译，只做逐段中文大意 + 关键句 + 正规原文链接；已过保护期的老歌才给完整中文翻译，并注明依据文本。存疑按受保护处理。
6. **诚实标注缺口**：找不到可靠歌词页/封面/资料就老实写明，不放死链、不拿其他地区链接冒充、不编造典故。公开文案只用自然歌迷语言，不出现内部制作口吻。
7. 交付前整面审计：计数对账、链接逐条验证、封面真图目检、sitemap 与实际页面一致、生产 URL 实测打开新版。

## 访问统计（2026-12-12 木芽装，柏拉那批准）

全站 25 个 HTML 页面已加 Vercel Web Analytics 脚本（`/_vercel/insights/script.js`，</body> 前）。隐私友好、无 cookie，只数人头：每天访客/浏览量、来源、热门页面。数据在 Vercel 项目 life-singers 的 Analytics 页查看。注意：需在 Vercel 后台为项目启用 Web Analytics 后脚本才开始上报；新页面记得带上这段脚本。
