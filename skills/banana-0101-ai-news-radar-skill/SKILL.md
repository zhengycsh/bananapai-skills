---
name: banana-0101-ai-news-radar-skill
version: "1.0"
description: "每日 AI 行业热点雷达与选题筛选技能（对应 ai-news-radar-sop v1.0）：抓取、过滤并按 27 篇公众号后台实证爆款模型筛选公众号与 B站可用选题，重点优先「热点免费入口 × 办公刚需交付物 × 专业 Skill 控制变量横评」高受众工业化产线，强制过滤小众参数快讯、教程强制“爆款壳+教程芯”且每周限1篇、防同话题连炒与控制日更配额。"
---
# banana-0101-ai-news-radar-skill (v1.0)

对应文档：`ai-news-radar-sop` v1.0（含办公刚需 Skill 工业化选题产线与 27 篇公众号后台实证选题门禁）。

Filter and structure cutting-edge AI news into high-performing content angles tailored for WeChat Official Accounts and Bilibili.

## When to Use

- The user asks for daily or weekly AI news, model releases, or GitHub trending projects.
- The user needs quick topic angles for a WeChat Official Account article or Bilibili video.
- The user wants to verify or summarize breaking AI announcements from X, GitHub, or official blogs.

## Empirical Topic-Selection Gates (27 篇后台实证 + 工业化产线硬门禁)

1. **优先放行的 4 类王牌选题（占长文 80% 以上配额）**:
   - **办公刚需 Skill / 工具工业化横评（主力高收藏产线）**：`[免费/白嫖大厂热点入口] + [办公刚需交付物：PPT/周报/海报/表格/会议纪要/剪辑/小红书图文] + [专业 Skill 控制变量横评 + 可抄 Brief 模板]`。大众受众面远胜纯技术向/极客向小众评测（如 orca），同一份测试 Brief 可反复复刻。
   - **国民大牌/顶流翻车或反差笑点**（谷歌、OpenAI、苹果、马斯克等，公域点击天花板最高）。
   - **破圈人物/国民企业家争议打假或资本局**（雷军、影视飓风、顶流创始人，评论与转发双高）。
   - **免费白嫖/额度重置/高价值平替工具清单**（实测分享率 6%–18.5%，专门负责拉高账号互动权重）。
2. **直接否决或强制换壳的 4 类低效选题**:
   - **纯小众模型代号/参数跑分快讯**（如陌生开源模型 + 几千亿参数）：不得直接做新闻快讯；除非能换壳成普通人立即可感知的「办公刚需交付物 / 省钱账 / 痛点实测 / 大厂对比」，否则直接淘汰。
   - **无热点借势的纯工具“保姆级教程”**（后台实证：9.6% 高分享率但仅 83 阅读）：严禁把纯工具教程当日常冷启动冲量主力！每周最多排 **1 篇**，且必须贴着大厂刚放免费额度/新功能的当天借势发，并强制采用 **「爆款壳（结果/省钱/冲突）+ 教程芯（前30%成片故事+后70%步骤与模板）」** 包装。
   - **同一热点连炒超过 48–72 小时**：同一大佬预热/跳票事件只选最狠的 1 个节点打透（首发稀缺或最终实锤），严禁连发 3–4 轮消耗粉丝耐心。
   - **超配额与同题双发**：公众号每天严格只推荐 **1 篇** 主力原创长文，绝不建议把刚发完的长文同题洗成贴图连发。
3. **长文 vs 贴图形式分流铁律**:
   - **原创长文**（篇均阅读约为贴图的 19 倍）：承接办公刚需 Skill 横评、大厂突发、顶流争议、反差笑点、换壳后的深度实测。
   - **公众号贴图（小绿书）**：严禁做新闻快讯或长文洗稿，只承接**免费工具/工作台清单、白嫖额度攻略、高收藏平替对比**（标题严控 ≤ 15 字，禁纯白底文字图）。

## Steps

1. **Gather & Filter**: Search for the latest verified AI news, viral X tech intel, trending Skills, and open-source repositories within the last 24 hours. Apply the Empirical Topic-Selection Gates above before presenting candidates.
2. **Structure Each News Item**: Present each item concisely with:
   - **Core Breakthrough & Mass Hook**: What changed in plain terms + which mass-recognizable brand/person/office deliverable makes ordinary readers click.
   - **Format Routing**: Explicitly tag as `公众号原创长文（办公刚需Skill横评）` / `公众号原创长文（热点观点）` / `高分享贴图清单` / `B站视频` (never recommend dual-posting the same topic as both 长文 and 贴图).
   - **Platform Angle**:
     - *公众号 (WeChat)*: Concrete click-worthy angle (zero obscure model-code/parameter-led or "保姆级教程/带你用" titles).
     - *B站 (Bilibili)*: Visual comparison, extreme stress-test, or workflow tutorial angle.
3. **Rank by Real Traffic Potential**: Put mass-appeal office-deliverable Skill reviews, breaking news, controversy, and free-value angles first, and clearly mark any niche technical release as「需大众爆款壳换壳」or skip it.

## Gotchas

- Avoid vague hype words. Always cite concrete capabilities, costs, or demo behaviors.
- Never recommend posting 4–6 WeChat items in a single day or repeating the same topic across consecutive days.

---

## 统一工程约定（bananapai-skills）

- **双轴分诊视角**：判断选题时区分 **流量盘分**（点击与讨论）与 **立人设分**（高价值信任），优先产出「大众第一直觉 → 一手证据真相 → 反常识结论」。
- **Agent 蒸馏优先**：做图文卡片时由 Agent 重写完整句子（零省略号机械截断），排版与渲染交给配套引擎 [`bananapai-xhs-cards`](https://github.com/zhengycsh/bananapai-xhs-cards) / [`bananapai-radar`](https://github.com/zhengycsh/bananapai-radar)。
- **零硬编码本地路径**：任何 `<workspace>` / `<skills-dir>` 占位路径请按你本机目录配置。
