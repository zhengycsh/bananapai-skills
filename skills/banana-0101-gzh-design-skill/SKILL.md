---
name: banana-0101-gzh-design-skill
version: "1.0"
description: "微信公众号极简与多主题组件库排版引擎（v1.0，对接本地 C:\\Users\\a9518\\.skills-manager\\skills\\gzh-design-skill）。将 Markdown、Word(.docx)、PDF 或纯文本转换为可直接复制粘贴进微信公众号编辑器的合规 HTML，强制执行「文字内容永久零背景色」铁律（本文看点、正文段落、引言/提示框、表格、行内关键词一律纯白无灰底/彩底），内置 6 套主题组件库，支持自动章节编号、正文关键词下划线、高清图片/GIF、校验脚本 0 ERROR 放行与一键复制预览页。当用户提到「公众号排版」「极简排版」「微信排版」「gzh-design」「换一套公众号主题」或需要把已写好的文章排成公众号 HTML 时使用。"
---
# banana-0101-gzh-design-skill (v1.0)

微信公众号极简与多主题组件库排版引擎，核心组件库与校验脚本位于本机 `<skills-dir>/gzh-design-skill\`。本技能只负责把定稿内容排成粘贴进公众号编辑器不丢样式的合规 HTML，不混杂具体题材的写稿逻辑。

## 零、最高视觉红线：文字内容永久零背景色

- **严禁给任何文字内容块加背景色**：包括正文段落、「本文看点」三列导读卡、引言/金句框、提示框（NOTE/TIP/REFERENCE）、列表容器、表格表头与单元格、行内关键词高亮/荧光笔、标签胶囊、开源地址栏等，**一律保持纯白 `#FFFFFF` 或 `transparent`，严禁出现 `#FAFAFA`、`#F7F7F7`、`#F4F4F5`、`#E4E4E7` 等灰底或任何彩色背景色**。
- 层级区分仅通过 **纯白留白、`1px` 极细边框/顶线、左侧竖条、字重对比与下划线** 完成。

## 一、已注册主题速查（默认极简与题材匹配）

实际排版前先读取本地 `<skills-dir>/gzh-design-skill\references\theme-index.md`、对应主题文件 `theme-{id}.md` 以及通用增量库 `common-components.md`，组件 HTML 一律从组件库取（同时按第零条剥离文字块背景色），不凭记忆手写。

- **石墨极简风（`theme-graphite-minimal.md`，主色 `#52525B`）**：科技评论、大模型评测、专业观点、高端极简风（默认极简首选）。
- **摸鱼绿（`theme-moyu-green.md`，主色 `#059669`）**：教程、办公 Skill 测评、清单、工具盘点。
- **留白禅意风（`theme-zen-whitespace.md`，主色 `#4A5D52`）**：极简随笔、深度思考、情绪长文。
- **红白色系（`theme-red-white.md`，主色 `#DC2626`）**：深度分析、强观点、商业拆解。
- **摸鱼票据风（`theme-moyu-ticket.md`，主色 `#059669`）**：工具对比、评分卡评测。
- **橄榄手记（`theme-olive-journal.md`，主色 `#1e1f23` 配橙 `#ed7b2f`）**：内刊手记、深度复盘、系统性拆解。

## 二、标准排版工作流

1. **输入归一化**：接收 Markdown、`.docx`、`.pdf` 或纯文本。若用户输入「直接排 / 自动排 / 极简排版」，直接按题材匹配最合适主题，不反复提问。
2. **读取两份组件库**：从本地 `gzh-design-skill\references\` 读取目标 `theme-{id}.md` 与 `common-components.md`，一篇文章只用同一套主题组件，绝不跨主题混搭，并确保所有文字区域严格零背景色。
3. **封面图首行兼容铁律**：若文章带有 `baoyu-cover-image` + `banana3` 生成的 21:9 封面图，必须直接放在正文容器第一行，上方不加可见 `<h1>` 或多余装饰栏。
4. **智能排版处理**：
   - 按 `##` 顺序自动章节编号（`01/02/03`），目录导读精选前 3 个核心看点（纯白顶线，无灰底）。
   - 正文每段挑 1-3 个关键短语（4-15 字）加主题下划线；最强锚点加粗全文不超过 5 处。
   - 正文统一中文全角标点与弯引号，代码块内保持半角原样。
   - 尾部签名与 CTA 仅保留末尾唯一一处，不残留 `{{作者名}}` 占位符。
5. **平台红线与确定性校验**：
   - 严禁 `<style>`、`<script>`、`<div>`、`class`、`id`、`position:fixed/absolute/sticky`、`float`、`@media`、`display:grid`、CSS 变量、外部字体，以及任何文字内容背景色或渐变。
   - 所有样式全部内联 `style`，所有文字节点用 `<span leaf="">文字</span>` 包裹。
   - 落盘后运行本地 `<skills-dir>/gzh-design-skill\scripts\validate_gzh_html.py` 校验至 0 ERROR，再用 `scripts\wrap_preview.py` 生成带「复制到公众号」按钮的预览页。

---

## 统一工程约定（bananapai-skills）

- **写作与质检解耦**：先专注 1 个反常识主判断 + 一手真图/证据 + 感官翻译 + 坦白短板；字数、禁词、下划线与 HTML 校验统一交给后置脚本（见独立引擎 [`bananapai-gzh-writer`](https://github.com/zhengycsh/bananapai-gzh-writer)）。
- **零编造与纯白克制**：拿不到真图宁可停工标注 `[待补真实素材]`，严禁伪造推文框或编造数据；交付 HTML 优先纯白底 `#FFFFFF`。
- **账号名可配置**：文中 `{你的账号名}` 请替换为你自己的公众号名称。
