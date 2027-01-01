---
name: banana-0101-viral-hook-titles-skill
version: "1.0"
description: "多平台高点击标题与开头钩子技能（对应 viral-hook-titles-sop v1.0）：首选模仿 @leaf_sanren 极简硬核组合/实操结果风标题（短促克制、工具组合+反痛点+具体结果/招数、零浮夸词），结合 27 篇公众号后台实证门禁，为公众号、B站、小红书生成高 CTR 标题、封面大字与开篇钩子；强制严禁小众参数领衔、强制教程类“爆款壳+教程芯”改写，以及公众号贴图 ≤15 字完整短标题规范。"
---
# banana-0101-viral-hook-titles-skill (v1.0)

对应文档：`viral-hook-titles-sop` v1.0（极简硬核实操风首选 + 27 篇公众号后台实证标题门禁）。

Craft platform-native headlines, thumbnail/cover text, and opening hooks for AI content across WeChat Official Account, Bilibili, and Xiaohongshu.

## When to Use

- The user asks for title ideas, cover text, or thumbnail copy for an AI review, tutorial, or industry analysis.
- The user wants to optimize click-through rate (CTR) for a finished draft or video.

## 一、首选标杆标题风格（极简硬核组合 / 实操结果风，永久优先模仿）

主标题优先控制在 **14–22 字**，短促克制、高信息密度、零廉价营销情绪词，让读者 2 秒内一眼看懂「用什么组合 + 省了什么成本/避了什么坑 + 做出什么结果 + 几招/几步/几条」：

1. **工具/主体组合 + 动作结果 + 进度数字**
   - 模板：`[工具A] + [工具B] [核心动作/交付结果] 0-1 / 0-100`
   - 标杆例：`Antigravity + Gemini 4 自动化剪辑 0-1`、`GPT-6.3 + Google Pro 零成本做数字人`、`一个人 + AI 跑通 TikTok 爆款矩阵`、`微信 + Antigravity + Obsidian 搭知识库 0-100`
2. **反痛点前置 + 具体解法与招数**
   - 模板：`不[痛点成本]，[普通条件]也能[高价值结果]：[主体] N招 / N个实测办法`
   - 标杆例：`不买显卡，老电脑渲 3D 大片：GPT-6.3 四招`、`无需逆向，让 AI 直接替你输出剪映分层草稿`、`数字人口播不拍不剪不贵：6 个实测省钱办法`、`不拍视频做口播：数字人怎么选、怎么调、怎么建`
3. **高密数字清单 + 真实成片/翻车实录**
   - 模板：`[场景/工具组合]：N种搭法与 M条成片` / `N步出片与 M次翻车实录`
   - 标杆例：`Google 会员做 AI 视频：5 种搭法与 6 条成片`、`抖音起号王炸组合：5 步出片与 3 次翻车实录`
4. **具体项目/动作 + 围观数或反推动作 + 一句话定性**
   - 模板：`[项目]：[真实数据]围观的[具体定位]` / `反推一切：用[工具]逆向[高价值产物]`
   - 标杆例：`SeeCut：7 万人围观的 AI 口播精剪开源项目`、`反推一切：用 Antigravity 逆向爆款视频提示词`

## 二、Empirical WeChat Title Gates (27 篇后台实证硬红线)

1. **大牌/热点题材辅助模型**：
   - **国民大牌/顶流翻车与反差笑点**、**破圈顶流争议打假或爽感局**、**免费白嫖/省钱账/成本对立**。
2. **严禁 2 类“秒死冷启动”的标题写法**：
   - **小众冷门代号/晦涩参数领衔**：严禁 `MAGI-2`、`4820亿参数`、`LibTV`、`3.6T`、`xQc` 等路人零认知词冲在标题最前面；大众熟知工具/模型（如微信、Google、Gemini、GPT、Grok、Claude、剪映、Obsidian、抖音、TikTok）可直接用于组合标题。
   - **营销号浮夸词与说教教程腔**：严禁「震惊」「封神」「彻底炸裂」「全网疯传」「带你用」「手把手教学」「一文读懂」「深度解析」「都说了什么？」。
3. **公众号贴图（小绿书）短标题硬红线**：
   - 严格控制在 **≤ 15 个汉字** 且语义完整，防止信息流截断成半句话。

## Steps

1. **WeChat Official Account (公众号 - 5 Options + 1 条 ≤15 字贴图短标题)**:
   - 默认优先按第一部分「极简硬核组合 / 实操结果风」输出，短促直给（14–22 字），具体工具/场景 + 省钱省力动作 + 明确数字/成片/翻车实录。
2. **Bilibili (B站 - 5 Options + Thumbnail Copy)**:
   - Pair each title with a 4 to 8 character **封面大字 (Thumbnail Text)** that complements rather than repeats the title.
3. **Xiaohongshu (小红书 - 5 Options + Cover Headline)**:
   - Focus on immediate pain-point resolution, free/easy workflows, or concrete numbered methods (≤ 20 Chinese characters).

## Gotchas

- Ensure Bilibili thumbnail text and video title create curiosity together instead of duplicating the exact same words.
- Match the tone of a credible hands-on AI creator: crisp, concrete, restrained, and grounded in real results.

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
