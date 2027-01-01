---
name: banana-0101-ygg-yinguoguantou-video-skill
version: "1.0"
description: "抖音/B站/YouTube 爆款商业与县域产业拆解视频生产引擎（v1.0）。融合「因果罐头」增量演绎法与「小Lin说/video-shotcraft」3D 旗舰配方卡（3D倾斜平面地图、3D宏观物理天平、3D行情曲线、3D等轴立体金砖柱）+ 全系统字幕永久禁止背景板铁律 + 严禁前台素材重复铁律（单期18-24+张真实新闻实拍与独立纪实素材）+ 100% 解说词字级 cue_t 音画同步 + 永久禁用 cinetic 与廉价电子合成音效/合成BGM。"
---
# banana-0101-ygg-yinguoguantou-video-skill (v1.0 - 因果罐头 × 小Lin说 3D 高定商业拆解引擎)

专用于制作 **16:9 横屏（`1920x1080`，`30fps`）** 高信息密度商业故事与县域产业拆解中长视频（支持品牌去水印多号分发）。

## 一、最高优先级永久铁律（Hard Rules v1.0）

1. **全系统字幕永久禁止背景板（ZERO SUBTITLE BOX）**：
   - 字幕严禁添加任何黑底/半透明背景框、圆角胶囊或边框（`background: transparent !important; border: none !important;`）。
   - 仅允许纯白粗体字（`#FFFFFF`，`36–40px` Bold）配强黑描边与多重阴影（`-webkit-text-stroke` + `text-shadow`），底部安全区 `bottom: 36px`，单行节奏短句。
2. **严禁前台图片素材重复使用（Zero Visual Recycling）**：
   - 严禁全片仅用 5–6 张图来回复用！单期 8–10 分钟长片必须准备 **18–24 张以上互不重复的素材**，优先从权威新闻报道（新华网、中国新闻网、澎湃新闻、Wikimedia Commons CC）提取真实实拍图并标注来源，再辅以差异化纪实场景图；每张前台取景框图全程最多出现 1 次。
3. **严禁两三个模板来回套：强制多品类高定配方卡混编（跨库调用小Lin说旗舰 3D 卡）**：
   - 除常规取景框与数据卡外，必须随口播语境调用 **20+ 种独立视觉配方卡**，核心包含：
     - **`xl_3d_geo_map_pro`**：3D 倾斜平面中国/东亚矢量地图（`perspective(1400px) rotateX(40deg)` + 陆地立体挤压厚度 + 3D 垂直发光数据柱 + 3D 抛物线航迹弧）。
     - **`xl_3d_macro_scale_balance`**：3D 宏观物理天平博弈卡（横梁随口播左右筹码实时物理倾斜）。
     - **`xl_3d_candlestick_rollercoaster`**：3D 倾斜价格/销量曲线走势图（带动态光标与里程碑旗标）。
     - **`xl_3d_vault_stack_bars`**：3D 等轴立体柱状舞台（三面金属高光柱体随口播逐根拔地而起）。
     - **高密度图解卡**：10 格/85 格随机炸亮点阵、三座红山成本大山、5 公里环形供应链雷达、48 小时表盘倒计时、1→2→4 裂变树、五块错开金色跳板。
4. **100% 解说词驱动的字级音画同步（Word-Level `cue_t`）**：
   - 绝不把多句合并为静态图！每个分镜内部拆解 2–4 个子动画触发点（`p1 / p2 / p3`），**口播未念到该词前元素严格保持隐藏，念到瞬间以物理阻尼精准弹出/倾斜/画线/滚数**，让画面精准阐释每一句解说词。
5. **永久禁用 `cinetic` 与廉价电子合成音效/合成 BGM**：
   - 严禁引入 `cinetic`；严禁 NumPy/电子合成 whoosh/beep/tick/合成贝斯；默认 **100% 纯净真人感人声直出**（播客清亮 EQ + `-16 LUFS`），停顿气口严格保持当前帧防闪屏。

---

## 统一工程约定（bananapai-skills）

- **竖屏与首帧铁律**：默认优先 **9:16 竖屏**（2K `1440×2560` 或 `1080×1920`），第 0 帧即完整封面；如本 Skill 用于特定横屏无口播品类，请以用户显式要求为准。
- **纯净声场与禁令**：永久禁用 `Leonxlnx/cinetic` 与连续 `50–120Hz` 正弦波嗡嗡底噪；配套分镜导演校验、词锁 SRT 与 15s MP4 最小样板见 [`bananapai-video-factory`](https://github.com/zhengycsh/bananapai-video-factory)。
