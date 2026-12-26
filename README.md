<p align="center">
  <img src="./docs/readme-cover.png" alt="bananapai-skills — 6 个开源创作者 Agent Skills 一键聚合入口" width="100%">
</p>

# bananapai-skills

[![CI](https://github.com/zhengycsh/bananapai-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/zhengycsh/bananapai-skills/actions/workflows/ci.yml)
[![Skills](https://img.shields.io/badge/Agent%20Skills-6-1E293B?style=flat-square)](#套件清单)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-78716C?style=flat-square)](#套件清单)

把 **6 个独立开源创作者 Skill** 串成一条线：**抓热点 → 去 AI 味 → 写公众号 → 拆小红书图卡 → 出 9:16 竖屏视频 → 漏斗复盘打包**。提供统一 `.claude-plugin/marketplace.json` 与一份真实「一鱼三吃」成品演示包。

## 一键安装

把下面这句话发给你的 Agent（Claude Code / Codex / Antigravity / Cursor）：

```text
帮我查看 https://github.com/zhengycsh/bananapai-skills/.claude-plugin/marketplace.json 并按需安装其中的 Skill
```

## 套件清单

| Skill | 作用 | 协议 |
| :--- | :--- | :---: |
| [bananapai-radar](https://github.com/zhengycsh/bananapai-radar) | 17 权威信源 + 20 科技大佬 + 流量盘/立人设双轴分 + 3h 推飞书 | MIT |
| [bananapai-creator-rules](https://github.com/zhengycsh/bananapai-creator-rules) | 5 条写作铁律 + 整段黄金范本 + 18 组真假对照 | MIT |
| [bananapai-gzh-writer](https://github.com/zhengycsh/bananapai-gzh-writer) | 写作与质检解耦 + 纯白双皮肤 + 双引擎去 AI 味 + 轻量预设 | MIT |
| [bananapai-xhs-cards](https://github.com/zhengycsh/bananapai-xhs-cards) | Agent 蒸馏骨架 + 3:4 高清图卡 + 3 肤色 4 尺寸封面 | MIT |
| [bananapai-video-factory](https://github.com/zhengycsh/bananapai-video-factory) | 50 卡导演校验 + 177 国真实 3D 地图 + **15 秒可渲染 MP4 样板** | Apache-2.0 |
| [bananapai-creator-ops](https://github.com/zhengycsh/bananapai-creator-ops) | 人设契约 + 六层漏斗诊断 + 上游协议审计 + 纯净 zip 打包 | MIT |

## 同一选题「一鱼三吃」真成品演示

打开 [`showcase/potato-one-topic-three-formats/`](./showcase/potato-one-topic-three-formats/) 直接查看同一条热点（302.8 万围观《土豆姐》）如何一条线产成：
- [`01-radar-card.json`](./showcase/potato-one-topic-three-formats/01-radar-card.json) — 流量盘 / 立人设双轴分与三段式破圈视角
- [`02-gzh-preview.html`](./showcase/potato-one-topic-three-formats/02-gzh-preview.html) — 纯白 `R=G=B` 一键可复制公众号预览页
- [`03-xhs-preview.html`](./showcase/potato-one-topic-three-formats/03-xhs-preview.html) — 6 张米纸衬线 `ivory-serif` 图卡预览 + `900×383` 粉底羽化封面
- [`04-video-demo-15s.mp4`](./showcase/potato-one-topic-three-formats/04-video-demo-15s.mp4) — 15 秒 `1080×1920` 竖屏安全区演示片（干净低音瞬态转场）
- [`BARE_VS_SKILL.md`](./showcase/potato-one-topic-three-formats/BARE_VS_SKILL.md) — 裸跑大模型 vs 挂上套件直观对照
