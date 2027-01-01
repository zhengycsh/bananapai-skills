---
name: banana-0101-sponsor-pitch-brief-skill
version: "1.0"
description: "品牌商单植入与软广脚本规范技能（对应 sponsor-pitch-brief-sop v1.0）：设计自然高转化的 AI 工具与 SaaS 原生植入角度与多平台文案，并强制执行高清全宽 GIF 4 招演示规范。"
---
# banana-0101-sponsor-pitch-brief-skill (v1.0)

对应文档：`sponsor-pitch-brief-sop` v1.0。

Turn brand briefs and product selling points into authentic, non-intrusive ad integrations tailored for WeChat Official Accounts, Bilibili videos, and Xiaohongshu posts.

## When to Use

- The user shares a brand's PR brief, product features, or sponsorship requirements.
- The user wants creative ways to weave a sponsor into an AI workflow tutorial, news roundup, or tool review without losing audience trust.

## Steps

1. **Extract Core Hook & Audience Pain Point**: Identify the single strongest real-world problem the sponsored product solves for AI users, creators, or developers.
2. **Generate 3 Integration Angles**:
   - **Angle 1: Workflow Embedded (工作流自然植入)** — Solve a real step inside a broader AI tutorial using the sponsor's tool.
   - **Angle 2: Pain-Point Contrast (痛点对比切入)** — Show the frustrating traditional way vs. how the sponsored tool handles it in seconds.
   - **Angle 3: Dedicated Hardcore Test (硬核实测专场)** — Put the product through a real task and highlight where it genuinely shines.
3. **高清全宽 GIF 4 招演示铁律（凡软广/商单图文插入产品动图必须执行）**:
   - **900px–1080px 超采样源图**：原始宽度拉到 `900px`–`1080px`（缩进 `677px` 正文区形成 1.3–1.6 倍超采样锐度，绝不放 480px 糊图掉价）。
   - **严控 4–6 秒高光切片**：只截 4–6 秒最炸裂的核心功能动作，保画质不糊；超过 10 秒的完整演示改用高码率内嵌 MP4 视频。
   - **全宽 100% 铺满 + 精致卡片框**：`width: 100%` 零左右多余留白 + `border-radius: 9px; border: 1px solid #D9DDE3; box-shadow: 0 1px 2px rgba(20, 28, 38, 0.06);`，100% 全彩 RGB。
   - **画面干净低噪点**：选用干净的产品 UI/渲染画面导出，避免 GIF 调色板噪点锯齿。
4. **Draft Platform-Ready Copy**:
   - **公众号版**: Smooth transition paragraph + concise feature breakdown + `[插入 900-1080px 全宽 4-6s 高清卡片 GIF]` cue + clear CTA placement.
   - **B站口播版**: 30 to 45 second conversational spoken script with `[画面演示提示]` so it feels like a genuine recommendation rather than reading a press release.
   - **小红书版 (Optional)**: Short benefit-driven paragraph suitable for a soft mention or dedicated tool-sharing post.

## Gotchas

- Strip out corporate buzzwords from the brand brief and translate them into concrete user benefits and real usage scenarios.
- Keep transitions natural so readers and viewers stay engaged through the sponsor segment.

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
