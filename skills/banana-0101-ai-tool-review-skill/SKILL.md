---
name: banana-0101-ai-tool-review-skill
version: "1.0"
description: "AI 工具与模型实测评测框架技能（对应 ai-tool-review-sop v1.0）：强制无实测成果不得写评测文（必带成品图/成片GIF，缺素材先实跑或搜索补齐）、压力测试提示词、竞品对比评分卡与高清全宽 GIF 4 招录制规范。"
---
# banana-0101-ai-tool-review-skill (v1.0)

对应文档：`ai-tool-review-sop` v1.0。

Design repeatable, high-signal hands-on benchmarks and structured review outlines for AI models and tools.

## 最高铁律：无实测成果不得写评测文

- **评测的核心就是成果**：任何 AI 模型、工具或 Skill 的评测文，必须展示**使用该评测标的真实跑出来的高质感成果图或成品 GIF**（至少 2–4 张高清成果展示）。
- **缺成果先实跑或搜索补齐**：手头没有实测成果图时，必须先动手实跑出成品或联网搜索一手实测成果案例，严禁只放软件界面截图或空口介绍功能就写评测文。

## When to Use

- The user mentions testing or reviewing a new LLM, image/video generator, AI coding IDE, or agent tool.
- The user asks for benchmark prompts, edge-case tests, or a comparison matrix between competing AI products.

## Steps

1. **Define Test Dimensions**: Select 3 to 4 core dimensions relevant to the tool category (e.g., for LLMs: complex reasoning, coding accuracy, instruction following, speed/cost; for media models: prompt adherence, motion consistency, text rendering).
2. **Generate Stress-Test Prompts**: Provide concrete, copy-pasteable test prompts (for beginner-facing tutorials, merge into a single all-in-one prompt rather than fragmented multi-step prompts) designed to expose real differences:
   - *Baseline Test*: Standard real-world workflow task (prioritize high-demand office deliverables: PPT, weekly reports, posters, spreadsheets, short videos).
   - *Edge-Case / Trap Test*: Multi-constraint or adversarial prompt where weaker models fail (keep funny/revealing first-draft fails or real quota pitfalls as authentic proof).
   - *Visual / Demo Showcase*: High-impact finished deliverable output (rendered slides, posters, apps, or crisp 4–6s WeChat GIF).
3. **高清全宽 GIF 4 招录制与交付铁律（实测动图必须执行）**:
   - **900px–1080px 超采样源图**：导出宽度必须为 `900px`–`1080px`（`20fps+` 丝滑不掉帧、`dither=none` 干净低噪点，绝不出 480px 糊图）。
   - **严控 4–6 秒高光切片**：只切 4–6 秒最震撼的成品展示或核心动作高光；超过 10 秒的长演示直接输出高码率 1080p/4K MP4 视频。
   - **全宽 100% 铺满 + 精致卡片框**：正文排版统一 `width: 100%` 零左右多余留白 + `border-radius: 9px; border: 1px solid #D9DDE3; box-shadow: 0 1px 2px rgba(20, 28, 38, 0.06);`，100% 全彩 RGB。
   - **画面干净低噪点**：选择背景干净、色彩过渡平滑的成品画面，避免 256 色 GIF 产生杂色锯齿。
4. **Build the Comparison Matrix**: Output a clean Markdown table comparing the target tool against 1 to 2 main competitors across features, pricing/limits, and actual test performance.
5. **Draft Verdict & Takeaways**: Summarize who should switch, what the real bottlenecks/quota limits are, and a one-sentence conclusion.

## Gotchas

- Never publish a review without tangible output showcase images/GIFs from the evaluated tool.
- Do not use generic placeholder prompts. Write complete, ready-to-run prompts tailored to the specific tool.

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
