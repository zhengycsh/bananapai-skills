<p align="center">
  <img src="./docs/readme-cover.png" alt="bananapai-skills — 6 个核心引擎 + 20 个细分工作流 Skill 一键聚合入口" width="100%">
</p>

# bananapai-skills

[![CI](https://github.com/zhengycsh/bananapai-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/zhengycsh/bananapai-skills/actions/workflows/ci.yml)
[![Core Repos](https://img.shields.io/badge/Core%20Repos-6-1E293B?style=flat-square)](#一6-个独立开源核心引擎)
[![Modular Skills](https://img.shields.io/badge/Modular%20Skills-20-EAB308?style=flat-square)](#二20-个-banana-0101---skill-细分工作流技能)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-78716C?style=flat-square)](#一6-个独立开源核心引擎)

把 **6 个独立开源创作者核心引擎** 与 **20 个统一命名（`banana-0101-*-skill`）的细分工作流技能** 收进同一个入口：**抓热点 → 拟标题 → 去 AI 味 → 写公众号 → 拆小红书图卡 → 出竖屏/节奏视频 → 接商单与漏斗复盘**。

## 一键安装

把下面这句话发给你的 Agent（Claude Code / Codex / Antigravity / Cursor）：

```text
帮我查看 https://github.com/zhengycsh/bananapai-skills/.claude-plugin/marketplace.json 并按需安装其中的 Skill
```

## 一、6 个独立开源核心引擎

| Skill 仓库 | 作用 | 协议 |
| :--- | :--- | :---: |
| [bananapai-radar](https://github.com/zhengycsh/bananapai-radar) | 17 权威信源 + 20 科技大佬 + 流量盘/立人设双轴分 + 3h 推飞书 | MIT |
| [bananapai-creator-rules](https://github.com/zhengycsh/bananapai-creator-rules) | 5 条写作铁律 + 整段黄金范本 + 18 组真假对照 | MIT |
| [bananapai-gzh-writer](https://github.com/zhengycsh/bananapai-gzh-writer) | 写作与质检解耦 + 纯白双皮肤 + 双引擎去 AI 味 + 轻量预设 | MIT |
| [bananapai-xhs-cards](https://github.com/zhengycsh/bananapai-xhs-cards) | Agent 蒸馏骨架 + 3:4 高清图卡 + 3 肤色 4 尺寸封面 | MIT |
| [bananapai-video-factory](https://github.com/zhengycsh/bananapai-video-factory) | 50 卡导演校验 + 177 国真实 3D 地图 + **15 秒可渲染 MP4 样板** | Apache-2.0 |
| [bananapai-creator-ops](https://github.com/zhengycsh/bananapai-creator-ops) | 人设契约 + 六层漏斗诊断 + 上游协议审计 + 纯净 zip 打包 | MIT |

## 二、20 个 `banana-0101-*-skill` 细分工作流技能

> 全部目录名与 YAML `name:` 字段均已严格统一为 **`banana-0101-...-skill`**，已完成本机路径脱敏、账号名占位符化，并追加统一工程约定（写作/质检解耦、双轴分诊、禁 `cinetic` 与嗡鸣底噪），由 GitHub Actions CI 自动守门。

### 公众号与长文（9 个）

| Skill | 简介 |
| :--- | :--- |
| [`banana-0101-gzh-ai-tutorial-viral-skill`](./skills/banana-0101-gzh-ai-tutorial-viral-skill/SKILL.md) | 公众号「小白 AI 实操教程（爆款壳+教程芯）」独立长文引擎（v1.0）：强制标题模仿 @leaf_sanren 极简硬核组合/实操结果风（如「工具A + 工具B 自动化XX … |
| [`banana-0101-gzh-design-skill`](./skills/banana-0101-gzh-design-skill/SKILL.md) | 微信公众号极简与多主题组件库排版引擎（v1.0，对接本地 C:\\Users\\a9518\\.skills-manager\\skills\\gzh-design-skill… |
| [`banana-0101-gzh-github-roundup-skill`](./skills/banana-0101-gzh-github-roundup-skill/SKILL.md) | 公众号「GitHub 开源神器分享」独立技能（对应 gzh-github-roundup-sop v1.0）：专用于面向普通上班族和大众读者的免费开源 AI/办公神器合集。强制… |
| [`banana-0101-gzh-office-skill-review-skill`](./skills/banana-0101-gzh-office-skill-review-skill/SKILL.md) | 公众号「办公刚需 Skill 与 AI 工具控制变量横评」独立爆款长文引擎（v1.0）：专用于「热点免费入口 + 职场刚需交付物 + 装上专业 Skill」控制变量横评。强制标… |
| [`banana-0101-gzh-tech-opinion-skill`](./skills/banana-0101-gzh-tech-opinion-skill/SKILL.md) | 公众号「科技观点解密」独立 SOP（Track A 升级版 v1.0）：专用于 AI 热点评论、行业观察、人物/创始人/大厂观点拆解。强制执行极简硬核组合/实操结果风标题（模仿… |
| [`banana-0101-jianxinlu-mimeng-skill`](./skills/banana-0101-jianxinlu-mimeng-skill/SKILL.md) | 「见心录」公众号爆款图文生产技能（对应 jianxinlu-mimeng-sop v1.0），强制执行 Humanizer-zh 与 KKKKhazix/human-writi… |
| [`banana-0101-jianxinlu-sop-v43-master-skill`](./skills/banana-0101-jianxinlu-sop-v43-master-skill/SKILL.md) | 「见心录」情感职场爆款图文通用总纲 SOP（v4.3 · 全大模型直用版）（来源 SOP：「见心录」情感职场爆款图文通用总纲 SOP（v4.3 · 全大模型直用版）.html）… |
| [`banana-0101-jianxinlu-sop-v43-quick-skill`](./skills/banana-0101-jianxinlu-sop-v43-quick-skill/SKILL.md) | 「见心录」SOP v4.3 速读精简版（全大模型直用）（来源 SOP：「见心录」SOP v4.3 速读精简版（全大模型直用）.html）— 仅供快速阅读，给其他大模型执行请复制… |
| [`banana-0101-llm-review-wechat-viral-skill`](./skills/banana-0101-llm-review-wechat-viral-skill/SKILL.md) | 公众号大模型实测爆款图文规范总纲完整版（对应 llm-review-wechat-viral-sop v1.0）：含 13 条一票否决铁律、5 幕情绪过山车叙事、前 5 句生死… |

### 多平台图文与运营（7 个）

| Skill | 简介 |
| :--- | :--- |
| [`banana-0101-ai-news-radar-skill`](./skills/banana-0101-ai-news-radar-skill/SKILL.md) | 每日 AI 行业热点雷达与选题筛选技能（对应 ai-news-radar-sop v1.0）：抓取、过滤并按 27 篇公众号后台实证爆款模型筛选公众号与 B站可用选题，重点优先… |
| [`banana-0101-ai-tool-review-skill`](./skills/banana-0101-ai-tool-review-skill/SKILL.md) | AI 工具与模型实测评测框架技能（对应 ai-tool-review-sop v1.0）：强制无实测成果不得写评测文（必带成品图/成片GIF，缺素材先实跑或搜索补齐）、压力测试… |
| [`banana-0101-gzh-bilibili-xhs-repurpose-skill`](./skills/banana-0101-gzh-bilibili-xhs-repurpose-skill/SKILL.md) | 公众号、B站、小红书一稿多发改写技能（对应 gzh-bilibili-xhs-repurpose-sop v1.0）：将单一选题适配为多平台原生稿件，全程贯穿活人感与真实生活/… |
| [`banana-0101-sponsor-pitch-brief-skill`](./skills/banana-0101-sponsor-pitch-brief-skill/SKILL.md) | 品牌商单植入与软广脚本规范技能（对应 sponsor-pitch-brief-sop v1.0）：设计自然高转化的 AI 工具与 SaaS 原生植入角度与多平台文案，并强制执行… |
| [`banana-0101-viral-hook-titles-skill`](./skills/banana-0101-viral-hook-titles-skill/SKILL.md) | 多平台高点击标题与开头钩子技能（对应 viral-hook-titles-sop v1.0）：首选模仿 @leaf_sanren 极简硬核组合/实操结果风标题（短促克制、工具组… |
| [`banana-0101-x-ai-growth-master-skill`](./skills/banana-0101-x-ai-growth-master-skill/SKILL.md) | Master X (Twitter) growth engine for Chinese AI/Tech creators, forked and wrapped on top… |
| [`banana-0101-xhs-wechat-pic-skill`](./skills/banana-0101-xhs-wechat-pic-skill/SKILL.md)（3 文件） | 小红书图文与公众号贴图（小绿书）专属默认技能（v1.0）。凡用户要求创作小红书图文、公众号贴图，或飞书审批渠道选中「小红书」「公众号贴图」时必须优先使用本技能。视觉严格限定仅参… |

### 视频生产（4 个）

| Skill | 简介 |
| :--- | :--- |
| [`banana-0101-vibe-knowledge-film-skill`](./skills/banana-0101-vibe-knowledge-film-skill/SKILL.md)（17 文件） | 抖音「Vibe知识大赏」式的无旁白知识短片（v1.0）：2–5 分钟、16:9、没有人声，观众读底部一行字幕，同时看屏上把这句话演出来。核心是讲解设计：给每个概念找一个外行认得… |
| [`banana-0101-xiangbuhuo-video-shotcraft-business-skill`](./skills/banana-0101-xiangbuhuo-video-shotcraft-business-skill/SKILL.md) | 财经与商业科普（如《经济学原理》、曼昆经济学、财商认知、宏观商业拆解）专属 2K 横屏短视频生成引擎（v1.0）。1:1 融合抖音百万赞账号「向不惑」开篇三板斧（流金书海脑图背… |
| [`banana-0101-xwl-xiaolin-video-shotcraft-skill`](./skills/banana-0101-xwl-xiaolin-video-shotcraft-skill/SKILL.md) | 融合《小Lin说》纯净源可溯高定视觉配方卡引擎（v1.0，共 79 张纯净卡：原 75 张 + 旗舰 4 卡：真实 Natural Earth 110m 3D 平面透视世界地图… |
| [`banana-0101-ygg-yinguoguantou-video-skill`](./skills/banana-0101-ygg-yinguoguantou-video-skill/SKILL.md) | 抖音/B站/YouTube 爆款商业与县域产业拆解视频生产引擎（v1.0）。融合「因果罐头」增量演绎法与「小Lin说/video-shotcraft」3D 旗舰配方卡（3D倾斜… |

## 三、同一选题「一鱼三吃」真成品演示

打开 [`showcase/potato-one-topic-three-formats/`](./showcase/potato-one-topic-three-formats/) 直接查看同一条热点（302.8 万围观《土豆姐》）如何一条线产成：
- [`01-radar-card.json`](./showcase/potato-one-topic-three-formats/01-radar-card.json) — 流量盘 / 立人设双轴分与三段式破圈视角
- [`02-gzh-preview.html`](./showcase/potato-one-topic-three-formats/02-gzh-preview.html) — 纯白 `R=G=B` 一键可复制公众号预览页
- [`03-xhs-preview.html`](./showcase/potato-one-topic-three-formats/03-xhs-preview.html) — 6 张米纸衬线 `ivory-serif` 图卡预览 + `900×383` 粉底羽化封面
- [`04-video-demo-15s.mp4`](./showcase/potato-one-topic-three-formats/04-video-demo-15s.mp4) — 15 秒 `1080×1920` 竖屏安全区演示片（干净低音瞬态转场）
- [`BARE_VS_SKILL.md`](./showcase/potato-one-topic-three-formats/BARE_VS_SKILL.md) — 裸跑大模型 vs 挂上套件直观对照

---

<p align="center">
  <sub>MIT / Apache-2.0 · Made openly by <a href="https://github.com/zhengycsh">bananapai</a></sub>
</p>
