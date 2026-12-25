# 黄金现代 Bento 骨架、悬浮胶囊导航与正式上线视图契约（v2.0.1）

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建与 `reconstruct` 重构桌面/Web/移动工作台时必读本文件，彻底根除“满屏 1px 灰线框套框、死板 200px 左树菜单、原生 `<select>` 下拉框、山寨 CSS 假公章、以及自证免责小广告”的传统后台感）

## 目录

- [1. 正式上线生产视图契约与反 ERP 框线四大铁律](#1-正式上线生产视图契约与反-erp-框线四大铁律)
- [2. 旗舰骨架 A：60px 悬浮窄胶囊图标轨 + 居中胶囊页签 + 无边框空气感 Bento](#2-旗舰骨架-a60px-悬浮窄胶囊图标轨--居中胶囊页签--无边框空气感-bento)
- [3. 旗舰骨架 B：柔和玻璃渐变工作坊与无边框软托盘文档台（拒绝山寨假公章）](#3-旗舰骨架-b柔和玻璃渐变工作坊与无边框软托盘文档台拒绝山寨假公章)
- [4. 现代高精微组件规范（胶囊下拉、单柱聚光图表与纯净 1.6px SVG）](#4-现代高精微组件规范胶囊下拉单柱聚光图表与纯净-16px-svg)

---

## 1. 正式上线生产视图契约与反 ERP 框线四大铁律

即使使用最强推理模型，只要掉进“画灰线切格子 + 写免责提示”的惯性，界面就会立刻变成丑陋压抑的传统后台。编码前必须 100% 遵守以下四条铁律（均由 `scripts/audit_ui_code.py --strict` 硬报错拦截）：

1. **铁律一：正式上线生产视图契约 & 破旧立新令牌实装（零免责同义词、模拟边界仅入文档、禁止架空 `tokens.css`）**
   - **身份定位与边界隔离**：无论用户说“做界面”还是“做交互原型”，你交付的**就是最终上线给真实用户日常使用的正式版软件视图层**。若目标项目宪章要求“如实说明未连接真实打印设备或未读写磁盘”，**该声明只能写入 `README.md` 或 `使用说明.md` 文档，严禁以任何改写措辞写进 HTML/UI 界面像素**！
   - **严厉封杀（命中即 `error`）**：界面像素内**绝对禁止**出现任何解释“这是评审/演示/练习/未连设备”的文字——包括 `设计评审版`、`交互体验：`、`交互练习：`、`演练内容/练习材料`、`原型演示`、`虚构材料`、`版式示意 / 示意纸面 / 不展示原始内容`、`不会改动电脑文件 / 不会生成文件`、`不向打印机发送任务` 以及 `TEST-2026-0001` 等测试假编号！
   - **破旧立新（Clean-Slate）与禁止架空预设（`token.unused-export`）**：新建独立原型或重新设计时，**彻底忽略仓库内旧原型与旧 `UI规范.md` 的历史配色**，必须真实消费 `tokens.css` 中的 `var(--bg-canvas)`、`var(--bg-surface)`、`var(--accent-primary)` 等核心语义变量，严禁引入 `tokens.css` 后又在 `style.css` 里硬编码旧灰紫将其架空。
2. **铁律二：去边框化大圆角空气感（Zero-Border Airy Surfaces — 严禁满屏 1px 灰线框套框！）**
   - **为什么之前像老后台**：满屏用 `1px solid #e3e6ee` 和 `8px` 小方框切出顶栏、左栏、外面板、内列表，框里套框、线割线，天然就是老式 ERP 账本。
   - **现代高审美法则**：在明度 `97%` 的清透微雾大底板（`#F4F6F4`）上，所有主卡片一律采用 **`border: 0` 无边框 + `24px` 饱满大圆角 + 空气漫射浅柔影（`.atelier-airy-card`）+ `18px–22px` 充沛呼吸间距**；白卡片内部的子块一律采用 **`#F6F7F9` 无框圆角软托盘（`.atelier-soft-tray`，`border-radius: 16px`）** 或高明度微染色块（薄荷 `#DCF5EA` / 暖杏 `#FCECD8` / 柔紫 `#EAE5FE` 配深墨字），**彻底消灭框套框灰线**！
3. **铁律三：悬浮胶囊导航拓扑（告别“200px 死板左菜单树 + 48px 通栏横线顶条”与左上假面包屑）**
   - 一级模块页面**严禁在左上角塞 `工作空间 / XXX` 假面包屑**，严禁拉一条横跨全屏的 `border-bottom` 死板白顶条！
   - 优先采用 **左侧独立悬浮的 `60px` 宽圆角胶囊图标轨（`.atelier-pill-rail` 纯白柔影轨或 `.atelier-pill-rail-dark` `#14161D` 纯黑胶囊轨）** + **顶部居中悬浮胶囊分段页签（`.atelier-floating-tabs`）**，让整个画布通透舒展。
4. **铁律四：全面禁用浏览器原生 `<select>` 与山寨 CSS 假公章/假证件画框！**
   - **禁止裸 `<select>`（命中即 `error`）**：原生 Windows 下拉黑三角框会瞬间摧毁设计感，一律改用胶囊分段器或自定义圆角胶囊弹出选择器（`.atelier-pill-select`）；
   - **禁止山寨假公章框**：严禁用 HTML 粗糙拼贴黄框红圈“资料核验专用章”或医院挂号单式绿框表！改用**现代结构化 Bento 档案洞察卡（双色圆章图标 + `2×2` 无框软托盘元数据块 + 分段圆润胶囊健康度条）**与**洁净优雅的现代排版纸面卡**。

---

## 2. 旗舰骨架 A：60px 悬浮窄胶囊图标轨 + 居中胶囊页签 + 无边框空气感 Bento

适用于《标书助手》、资料资产库、项目协同、金融看板与现代桌面办公套件（对齐一线商业案例的通透呼吸布局与鲜活青柠/深炭反差节奏）：

```html
<div class="atelier-airy-canvas" style="min-height:100dvh;display:flex;flex-direction:column;gap:20px;">
  <!-- 顶部通透无分割线头部：左品牌标识 + 中央悬浮胶囊页签坞 + 右侧圆润胶囊搜索与操作 -->
  <header style="display:flex;align-items:center;justify-content:space-between;gap:16px;">
    <div style="display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;">
      <span style="width:36px;height:36px;border-radius:12px;background:#a3f53b;color:#111418;display:inline-flex;align-items:center;justify-content:center;">
        <!-- 1.6px 纯净 SVG 品牌图形 -->
      </span>
      <span>标书助手</span>
    </div>

    <nav class="atelier-floating-tabs" aria-label="核心模块切换">
      <button type="button" style="border:0;border-radius:9999px;padding:8px 18px;background:#14161d;color:#ffffff;font-size:13px;font-weight:600;">资质档案库</button>
      <button type="button" style="border:0;border-radius:9999px;padding:8px 18px;background:transparent;color:#5c6470;font-size:13px;font-weight:500;">智能收录核验</button>
      <button type="button" style="border:0;border-radius:9999px;padding:8px 18px;background:transparent;color:#5c6470;font-size:13px;font-weight:500;">标段资格配对</button>
    </nav>

    <button type="button" class="atelier-lime-cta atelier-interactive">+ 收录新资质</button>
  </header>

  <!-- 主体：左侧 60px 独立悬浮窄胶囊图标轨 + 右侧不对称无边框大圆角 Bento 网格 -->
  <div style="display:grid;grid-template-columns:60px minmax(0,1fr);gap:20px;align-items:start;">
    <aside class="atelier-pill-rail" aria-label="快捷工具轨">
      <!-- 42x42px 圆形图标按钮，激活态采用 #14161d 黑底白图标或 #a3f53b 青柠底黑图标 -->
    </aside>

    <!-- 无边框 24px 大圆角 Bento 矩阵（gap: 20px，零灰线切框！） -->
    <main style="display:grid;grid-template-columns:1.55fr 1fr;gap:20px;">
      <!-- 左列：大字阶核心指标卡 + 无边框圆润文件行卡片 -->
      <section class="atelier-airy-card">
        <!-- 34px 大数字（整数重墨 + 小数浅灰） + 内部 3 个 .atelier-soft-tray 无框分类软方块 -->
      </section>

      <!-- 右列：1 张带柔和暖绿内光晕的 #161920 深炭焦点卡 + 结构化无框元数据托盘详情卡 -->
      <aside style="display:flex;flex-direction:column;gap:20px;">
        <div class="atelier-contrast-anchor">
          <!-- 当前绑定标段齐套率 + 活力青柠胶囊主按钮 -->
        </div>
        <div class="atelier-airy-card">
          <!-- 选中档案的 2x2 .atelier-soft-tray 结构化字段矩阵（零山寨假红章！） -->
        </div>
      </aside>
    </main>
  </div>
</div>
```

---

## 3. 旗舰骨架 B：非仪表盘生产力工具的微观丰富度骨架（柔和 Bento 动作磁贴 + 多格式语义色标 + 画布器物控制轨）

当业务规格属于极简批处理工具（如《文档工作台》、批量排版/打印中心、格式转换器），**业务上不允许虚构 KPI 大数字或折线柱状图**时，严禁把画面退化成“8 条一模一样的单色列表 + 一张光秃秃白纸”！必须用以下**三项完全契合真实工具逻辑的微观丰富度组件**撑起一线商业质感：

1. **柔和微染 Bento 快捷动作磁贴（`.atelier-pastel-tile`，2–4 格错落色块）**：
   - 用高明度柔和微染色块（薄荷绿 `--tile-bg: #E3F7ED; --tile-ink: #123829`、冰川蓝 `#E6F0FE / #193B7A`、暖杏色 `#FDF0E1 / #6E3B10`）配合 `36×36px` 纯白圆角图标底托承载高频入口（如`添加文档`、`导入目录`、`版式差异预检`），替代苍白无趣的纯灰胶囊文字按钮。
2. **多格式差异化语义色标队列（`.atelier-filetype-badge`，拒绝列表同质化复读）**：
   - 队列中的文档条目必须呈现真实的格式与状态层次：`DOCX` 用靛蓝徽章（`#E5EEFF / #2454B5`）、`XLSX` 用翠绿徽章（`#E0F6EC / #16794F`）、`PDF` 用珊瑚橙徽章（`#FFE9E7 / #B8332A`），右侧辅以页数微胶囊与清晰状态点，彻底打破单色复读感。
3. **纸面预览画布的器物级悬浮控制轨（`.atelier-canvas-toolbar`）**：
   - 在洁净现代 A4 纸面画布上方或下方悬浮半透明毛玻璃胶囊控制条，内置**真实生产力控件**（如 `公文版心标尺` 开关、`排版前后对照` 分段胶囊、`90% / 100%` 缩放胶囊、`1 / 3 页` 翻页器），底部配 `#161920` 深炭悬浮执行控制坞与 `#A3F53B` 活力青柠主按钮。

---

## 4. 现代高精微组件规范（胶囊下拉、单柱聚光图表与纯净 1.6px SVG）

1. **自定义胶囊选择器（替代原生 `<select>`）**：
   - 使用 `<button type="button" class="atelier-pill-select">` 配合绝对定位的 `border-radius: 16px` 纯白无框柔影浮层菜单（`box-shadow: 0 18px 40px -10px rgba(15,23,42,0.12)`），点击展开圆角选项行。
2. **90% 灰雾陪衬 + 10% 单柱荧光聚光图表**：
   - 统计柱状图中，非焦点月份/分类一律使用 `#F1F3F5` 极淡圆角软柱（`border-radius: 12px`），仅将最高峰值或当前焦点柱点亮为 `#A3F53B` 活力青柠渐变（或柔和玻璃渐变），并在柱顶悬浮一枚 `#14161D` 深色圆角数值气泡！
3. **纯净 `1.6px` 矢量 `<svg>` 图标路径**：
   - 文件夹：`<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z"/>`
   - 文档：`<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>`
   - 打印机：`<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7" rx="1"/>`
   - 盾牌核验：`<path d="M12 3l7 3v6c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9V6l7-3z"/><path d="m9 12 2 2 4-4"/>`
