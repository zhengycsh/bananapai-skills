---
name: banana-0101-gzh-bilibili-xhs-repurpose-skill
version: "1.0"
description: "公众号、B站、小红书一稿多发改写技能（对应 gzh-bilibili-xhs-repurpose-sop v1.0）：将单一选题适配为多平台原生稿件，全程贯穿活人感与真实生活/工作切片，并强制执行高清全宽 GIF 4 招制作与排版规范。"
---
# banana-0101-gzh-bilibili-xhs-repurpose-skill (v1.0)

对应文档：`gzh-bilibili-xhs-repurpose-sop` v1.0。

Transform one core AI topic, test note, or script into native formats for WeChat Official Account (primary), Bilibili (primary), and Xiaohongshu (secondary).

## Universal Voice & Visual Rules

- **全平台活人感铁律**：Every adapted version (公众号 / B站 / 小红书) MUST sound like a real person sharing firsthand experience—never a cold news summary or templated marketing list. Naturally preserve or weave in 1–2 concrete everyday life/work moments, testing frustrations, or candid parenthetical side-comments (never fabricate fake trips, clients, or income). Ban stiff AI clichés (赋能、重塑、颠覆、总而言之、值得注意的是、先说结论).
- **高清全宽 GIF 4 招铁律（凡涉及公众号/图文动图演示必须执行）**：
  1. **900px–1080px 超采样源图**：原始宽度拉到 `900px`–`1080px`（缩进 `677px` 正文区形成 1.3–1.6 倍 Retina 超采样锐度，绝不传 480px 糊图）。
  2. **严控 4–6 秒高光切片**：每张 GIF 只切 4–6 秒最震撼核心动作高光，把体积预算全砸在画质上；超过 10 秒的长演示直接改用高码率（1080p/4K）内嵌 MP4 视频。
  3. **全宽 100% 铺满 + 精致卡片框**：正文主图与 GIF 统一 `width: 100%` 零左右多余留白，统一套 `border-radius: 9px; border: 1px solid #D9DDE3; box-shadow: 0 1px 2px rgba(20, 28, 38, 0.06);` 卡片框，100% 全彩 RGB。
  4. **画面干净低噪点**：优先选择色彩过渡平滑、背景干净的录屏或渲染片段导出，避免 256 色 GIF 起杂色和锯齿。

## When to Use

- The user provides raw test notes, a Bilibili video script, or a WeChat article and asks to adapt it for the other platforms.
- The user asks for a "one-to-many" content matrix across 公众号, B站, and 小红书.

## Steps

1. **WeChat Official Account (公众号 - Primary)**:
   - Use short, punchy, conversational paragraphs suitable for mobile reading with a clean minimalist layout (left-text-right-illustration cover as first image + centered CTA at end).
   - Mark clear visual insertion cues (e.g., `[插入 900-1080px 全宽 4-6s 高清卡片 GIF]`, `[插入X原帖截图]`, `[插入暖纸底卡通手账解释图]`) instead of static text walls.
   - Open with a vivid scene or candid reaction rather than a press-release summary, and close with a sharp personal verdict + centered CTA.
2. **Bilibili Video Script (B站 - Primary)**:
   - **0-15s Hook**: Start immediately with the most shocking test result, visual contrast, or relatable complaint in natural spoken Chinese.
   - **Body**: Structure into 3 crisp chapters with explicit `[画面/录屏提示]` cues alongside candid spoken narration (include real pitfalls or side-comments).
   - **Outro**: Summarize the core verdict and include a natural interaction prompt for comments/coins.
3. **Xiaohongshu Carousel Post (小红书图文 - Secondary)**:
   - Break the core value into a 3 to 6 slide outline (`封面` + `干货/拆解卡` + `观点互动页`), specifying the big text on each slide.
   - Write a natural, conversational short-paragraph caption (never robotic colon line-breaks) with 4–6 restrained icons, real takeaways, and 5–7 relevant tags.

## Gotchas

- Never copy-paste the exact same text across platforms. WeChat needs depth and readable rhythm; Bilibili needs spoken cadence and visual cues; Xiaohongshu needs scannable card layouts and immediate utility—all unified by authentic human presence (活人感).

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
