---
name: banana-0101-xwl-xiaolin-video-shotcraft-skill
version: "1.0"
description: "融合《小Lin说》纯净源可溯高定视觉配方卡引擎（v1.0，共 79 张纯净卡：原 75 张 + 旗舰 4 卡：真实 Natural Earth 110m 3D 平面透视世界地图 xl_3d_geo_map_pro、3D 财经过山车行情图 xl_3d_candlestick_rollercoaster、3D 宏观天平博弈 xl_3d_macro_scale_balance、3D 等轴金砖柱状舞台 xl_3d_vault_stack_bars）+ 100% 口播字级音画同步铁律 + 100% 全程 2K 实拍动态空镜铁律 + 《美国贸易逆差》开头 0–20s 600帧逐帧解剖蓝图 + 四大宗师圣经 + 5 大工业级系统 + Polish.tsx 五大入场动效原语 + UVR 零人声原声母带声场库。最高优先级铁律：全系统永久禁用 https://github.com/Leonxlnx/cinetic；严禁自创低级手绘伪地图/凑数卡；选卡优先级固定为 #1 小Lin说 → #2 video-shotcraft → #3 小五狼 → broll_clean。"
---
# banana-0101-xwl-xiaolin-video-shotcraft-skill (v1.0 — 真实 3D 平面世界地图 + 口播字级音画同步 + 全程 2K 实拍背景大师引擎)

> **历史版本冻结**：第 22 期（Ep22）永久冻结，禁止修改或重渲染；且任何情况下**禁止未经用户明确同意删除已交付完整成片**。
> **核心引擎文件**：
> - `ep_engine/stage_v63_master.html`（含真实 Natural Earth 110m TopoJSON 3D 平面世界地图 + 4 大财经旗舰 3D 卡 + 全卡字级 `cue_t` 音画同步）
> - `ep_engine/assets/countries-110m.json`（Natural Earth 110m 177 国真实矢量边界数据）
> - **云端备份（`02_共享音效与模板`，ID: `1dMXKVU8IjODHUnxFHMMiNxr8tv3xdhsb`）**：保留全部蓝图、模板与干净 SFX 库。

---

## 一、 最高优先级永久铁律（Hard Rules）

1. **永久禁用 `https://github.com/Leonxlnx/cinetic`**：严禁克隆、安装、导入、引用或调用其任何代码、预设与脚本。
2. **严禁伪地图与自创低级卡**：
   - 任何涉及国家、地区、央行、资本流动、贸易格局的画面，**必须使用 `xl_3d_geo_map_pro`**（基于 Natural Earth 110m 真实矢量边界 + 3D 倾斜平面透视 + 陆地立体挤压厚度 + 精确国界高亮 + 3D 垂直发光柱 + 抛物线航迹弧），**严禁使用手绘简笔多边形伪地图**。
   - 严禁恢复已删除的 20 张无出处/低级凑数卡（A3/B3/B4）。
3. **100% 口播字级音画同步铁律（Zero Premature Entry）**：
   - 所有地图地标、3D 柱状图、折线图节点、双栏拆解、Bento 卡片与大数字接管层，必须依据实测 `speech_start + vo_dur` 计算每个关键词的精确出声秒数 `cue_t`。
   - **口播未念到该词前，对应元素严格保持隐藏（`opacity: 0`）；念到瞬间精准触发入场动画与数字滚动**，杜绝动画抢跑。
4. **100% 全程 2K 实拍动态空镜铁律（Zero Dead Black/White Walls）**：
   - 全片 100% 镜头（包含 `xl_3d_white_chart` 白色 3D 数据图幕）必须底层铺设匹配主题的 2K Pexels 动态实拍空镜（叠加半透明电影暗幕 + 悬浮 3D 卡片），严禁出现纯黑死底或完全遮蔽背景的不透明死白墙。
5. **零配额 + 语境严配门禁**：`ENFORCE_PER_EPISODE_QUOTA = False`、`DEFAULT_FALLBACK = "broll_clean"`；优先级 **#1 小Lin说 → #2 video-shotcraft → #3 小五狼 → clean 2K B-roll**。
6. **音效唯一允许小林说纯净母带库**：
   - 使用去爆音连续循环 UVR BGM（截取干净中段 + 2200Hz LPF + 0.70s 余弦无缝衔接 + `-5 dB` 侧链压低），严禁出现周期性“啪啪”弹跳爆音。
   - SFX 仅在大转折、关键数据砸屏与重磅结论点精准踩点（全片约 12–16 次，严禁提前或高频乱弹）；严禁对母带使用 `ffmpeg loudnorm`。
7. **默认口播**：Fish Audio `s3-pro-free` 男声 **`wenrou`**（UUID: `a7c968dd2be045b9af21fbaa5ddabe60`）；底部双语字幕抬高至安全区（`padding-bottom: 38px`），单行节奏短句 + 关键词金色高亮。

---

## 二、 新增四大财经广电旗舰 3D 配方卡

1. **`xl_3d_geo_map_pro`（真实 Natural Earth 110m 3D 平面透视世界地图）**：
   - 真实 177 国矢量地形 + `perspective(1400px) rotateX(44deg)` 3D 倾斜平面舞台 + 6 层立体挤压陆地厚度与海岸辉光。
   - 念到某国瞬间，该国真实国界多边形立体亮起（香槟金/警示红），垂直射出 3D 发光数据柱 + 悬浮直立信息牌 + 地面雷达波纹 + 3D 立体抛物线资本流航迹。
2. **`xl_3d_candlestick_rollercoaster`（3D 倾斜财经行情过山车图）**：
   - 适配暴涨冲顶→史诗回调行情（如 2026 金价 `$5,602 → $3,658`），带真实价格曲线、红色瀑布回撤阴影区、动态价格光标头与口播精准弹出的事件里程碑旗标。
3. **`xl_3d_macro_scale_balance`（3D 宏观物理天平博弈卡）**：
   - 适配多空双重力量的动态拉锯（如“短期加息强美元抽水” vs “长期全球央行购金托底”），横梁随口播提及左右筹码实时发生物理倾斜与发光加权。
4. **`xl_3d_vault_stack_bars`（3D 等轴立体金砖/储备柱状舞台）**：
   - 真实三面等轴立体柱体（顶面/左侧/右侧高光金属材质），按口播时间点逐根拔地而起并滚动数字。

---

## 三、 四大宗师圣经与五大工业级系统参数（完整继承）

- **8 层 Z-Axis 视差栈**、**60-30-10 配色心理学**（图表幕白底公信力 + 权力幕深空香槟金 + 结论幕机构绿金）、**隐形剪辑 J-Cut / Eye-Trace / 呼吸气口**、**`Polish.tsx` 五大电影级入场原语**与 **-17.8 LUFS 母带响度标准**全部完整保留；75 张纯净源可溯卡（A1 7 + A2 14 + A4 35 + B1 10 + B2 9）与 4 张旗舰 3D 财经卡共同构成 **79 张纯净高定配方卡引擎**。

---

## 统一工程约定（bananapai-skills）

- **竖屏与首帧铁律**：默认优先 **9:16 竖屏**（2K `1440×2560` 或 `1080×1920`），第 0 帧即完整封面；如本 Skill 用于特定横屏无口播品类，请以用户显式要求为准。
- **纯净声场与禁令**：永久禁用 `Leonxlnx/cinetic` 与连续 `50–120Hz` 正弦波嗡嗡底噪；配套分镜导演校验、词锁 SRT 与 15s MP4 最小样板见 [`bananapai-video-factory`](https://github.com/zhengycsh/bananapai-video-factory)。
