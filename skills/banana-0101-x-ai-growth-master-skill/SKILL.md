---
name: banana-0101-x-ai-growth-master-skill
description: Master X (Twitter) growth engine for Chinese AI/Tech creators, forked and wrapped on top of open-source X-ops-skill (piupiuyao), xAI For-You algorithm skill (kangarooking/X-growth-skills), and 23 viral-x-posts formulas (shannhk), paired with CreatorHub Feishu unified approval and local workflows. Use whenever the user asks to run daily X ops/briefings, audit X profile or analytics, build 3-tier engagement lists, draft VALOR comments passing the Screenshot Test, generate/rewrite/remix X posts (AI creator teardowns, short video clips, prompts, tech opinions, real model tests, human-feel daily logs), run 48h Quote-stacking ("叠罗汉"), or optimize non-blue X reach.
---
# banana-0101-x-ai-growth-master-skill (v2.0 · 业界开源底座二创封装版)

基于三大业界开源 X 运营 Skill 二次封装并深度适配 **CreatorHub (`<workspace>/creatorhub\`)** 与**中文 AI/科技非蓝 V 账号**的统一增长引擎：
- **运营骨架二开自 `piupiuyao/X-ops-skill`**：4 模块闭环（Profile 画像与三层名单 → Daily Monitor 四维决策树 → Comment 截图测试引流 → Post 收藏/回复引擎）。
- **算法内核二开自 `kangarooking/X-growth-skills`（基于 `xai-org/x-algorithm`）**：Thunder 关注流 + Phoenix OON 全局推荐（60–70%）+ 候选隔离 + 正负动作加权（反 Rage-bait 负权重）。
- **爆款模板二开自 `shannhk/viral-x-posts`（Leon `@Unfungible` 23 公式）**：按目标（回复 / 曝光 / 权威 / 收藏）直选已验证结构。

---

## 一、本地铁律（非蓝 V 红线 + 统一素材库 + 安全防火墙）

1. **非蓝 V 字符红线（严格 `<= 260` X 加权字符）**：
   - 中文/全角标点/Emoji 算 **2**，英文/数字/空格/换行算 **1**。
   - 每条主帖 `tweet` 与首评 `first_comment` 必须 **`<= 260` 加权字符**（约 110–125 汉字），固定 `"long_text": false`。超长拆解或 Prompt/链接一律溢出到 `first_comment`。
2. **原生视频 & 高清全宽 GIF 规范**：
   - 非蓝 V 原生视频严格 **`<= 120s`**（黄金完播区间 **10s–60s**）。
   - 凡导出或使用 GIF：宽度 **900px–1080px**、时长 **4–6 秒**高光切片、全宽无黑边/白边、干净低噪点画面；超过 10 秒直接用高码率 MP4。
3. **统一本地媒体库 & 自动队列**：
   - 所有 X 视频/切片归档并复用 **`<workspace>/creatorhub\assets\media_library\03_视频\`**，短图文配图归档 **`<workspace>/creatorhub\assets\media_library\short_posts\`**。
   - 补货 JSON 写入 **`<workspace>/creatorhub\data\auto_x_inbox\`**（含 `source_title`, `archetype`, `score`, `tweet`, `first_comment`, `media_paths`, `long_text: false`）。
4. **主号零爬虫防火墙**：主号（`yuanchaozheng`）绝不执行高频抓取，所有热榜/海外爆帖均从 CreatorHub `daily_bus/latest.json`、`trend_radar.db` 或外部分析通道读取。

---

## 二、xAI For-You 算法核心准则（二开自 `x-foryou-algorithm`）

- **小号可凭单帖破圈（OON 60–70% + 候选隔离）**：Grok Transformer 对每条帖子独立评分，不依赖粉丝基数；**单帖内容质量与初始 30–60 分钟互动**是唯一杠杆。
- **高正权重动作优先**：优化 **回复（13.5x–27x）**、**主页点击+互动（24x）**、**停留时长（22x）**、**转发（20x）**、**收藏（10x）**，而不是只追廉价点赞（1x）。发帖后 **30 分钟内**必回评论（触发二回复 **75x** 助推）。
- **严防 Rage-bait 负权重陷阱**：引战/极端情绪虽能骗回复，但会触发 `block / mute / report` 强负权重，直接把账号综合分压死。必须坚持「有实证的锐评 + 可抄解药」，不做纯骂战。

---

## 三、四模块标准作业流（二开自 `X-ops-skill` + CreatorHub 闭环）

### Module 0 — 账号分阶段画像与三层互动名单
按粉丝量切换策略（当前 **Tier 1：0–500 粉冷启动期**，重心在「精准蹭评建声誉 + 高频短推测爆款」；500–2000 进 Tier 2；2000+ 进 Tier 3）：
- **层 1 · 标杆大号（50K+ 粉，3–5 个）**：AI 圈头部（如 `@elonmusk`、`@thsottiaux`、`@AnthropicAI` 等），抢发帖 **10–90 分钟内**神评蹭曝光。
- **层 2 · 同体量同 Niche 互助圈（±50% 粉丝，10–15 个）**：中文 AI/出海/独立开发博主，互关互评形成扩散圈（0–500 粉最核心层）。
- **层 3 · 潜力新人（5–10 个）**：内容优质的新号，主动评论建立早期信任。

### Module 1 — 每日三层热点扫描与四维决策树
每次运行先扫描三层数据：
- **Layer A（外部 24h 热榜）**：CreatorHub `daily_bus/latest.json` 国内多榜共振热点（知乎/B站/微博/掘金/IT之家）。
- **Layer B（X 圈层热点）**：三层名单与海外高赞 AI 帖；**0–2000 粉优先吃 Niche 小热点**（竞争几十条、受众精准、热度持续 1–3 天），不只挤几万条的大热点。
- **Layer C（自身数据复盘）**：对比**自身近 20 条有曝光推文均值/中位数**：`>= 5x` 均值 → **48 小时内触发 Quote 叠罗汉**；互动率 `>= 5%` 或 `>= 1.5x` 均值 → 加码同类；`< 3%` 且 0 涨粉（如纯新闻搬运、纯 GitHub 仓库列表）→ 直接砍掉。
- **四维打分决策树**（支柱匹配 / 视角独特 / 时效 / 可信度）：决定动作 = **立刻 QT 叠罗汉 / 只去神评 / 写借势帖 / 直接跳过**。同时顺手挑 2 个适合国内大流量的选题推飞书卡片提醒（匹配公众号长文 / 小红书图文 / 公众号贴图 Skill）。

### Module 2 — VALOR 评论引流与「截图测试」门禁（0–500 粉最高优先级）
- **选帖公式**：作者 10K–100K 粉（或当日超级热帖早期）、views 5K–50K、现有评论 `< 20`、发布 `< 90 分钟`、有明确论点；避开评论 `> 50` 或发布 `> 4 小时` 的旧帖。
- **五种高转化评论型**：增量价值 / 视角补充 / 善意反驳 / 问题延伸 / 真实挣扎（严格 `<= 260` 加权字符，零外链）。
- **铁律 · 截图测试（Screenshot Test）**：把这条评论单独截图发出去、完全没有上下文，陌生人看完会不会觉得有意思或有收获？**不会 → 立刻重写**（严禁 `"Great post!"` / `"学到了"` / `"太强了"` 类废话）。

### Module 3 — 内容配比与 23 套爆款公式速查（二开自 `viral-x-posts`）
**70% 高流量引擎 + 30% 活人信任池**（全程活人感，融入真实工位/生活切片，严禁编造假经历假收入，禁用「赋能/重塑/颠覆/范式转移/一文看懂/总而言之/划时代/深度解析」等 AI 腔）：
- **二创短视频（30%）**：AI 大佬访谈 30–60s 高光切片（带干净中文字幕）或 10–25s 爆款实测/视觉短视频，直发原生 MP4。
- **牛逼博主拆解（25%）**：用真实数据拆解 1 位 AI 创作者的爆款逻辑并自然 `@` 提及，延伸干货放 `first_comment`。
- **痛点解药 / 48h 叠罗汉（15%）**：用「反常识观点 / 踩坑秘密 / 三步保命清单」给可抄 Prompt（放首评），或 48 小时内 Quote 追击 5x 爆帖。
- **活人生活切片 + 理性反炒作（30%）**：朋友圈式真实碎碎念、动手实测翻车记录、冷静拆穿 AI 微商夸大宣传。

| 目标 | 首选公式（摘自 `viral-x-posts`） | 写法要点 |
| :--- | :--- | :--- |
| 冲回复 | 填空题 / 二选一 / 求建议 / 开放式结尾 | 结尾故意留 1 个低门槛回复入口 |
| 冲曝光 | 反常识观点（Contrarian）/ 故事钩子 / 踩坑秘密 | 前 25 字直接抛反差事实或具体数字 |
| 冲收藏 | 3 步清单 / 可抄 Prompt / 实测对比表 | 主帖给痛点与结论，完整模板放首评 |
| 建权威 | 案例拆解 / 截图实证 / 命名框架 | 具体数据 + 个人真实体感，不吹牛 |

---

## 四、发布前质量门禁（< 80 分重写）

- **一票否决**：`tweet` 与 `first_comment` 均 `<= 260` 加权字符、`long_text: false`、主帖零外链、0–1 个标签、无编造事实、评论通过「截图测试」。
- **100 分打分**：前 25 字钩子（25）+ 活人感与真实切片（20）+ 视频/博主/Prompt 实证（25）+ 反差视角与零负权重引战（15）+ 收藏/回复触发器（15）。

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
