# 黄金现代 Bento 骨架、正交导航与旗舰细节契约（v2.3.0 全项目通用）

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建与 `reconstruct` 重构全场景桌面、移动与 Web 产品时必读本文件，彻底根除“旧原型换皮克隆、左上角面包屑或冗余软件名顶条、一切原生下拉/筛选/方框复选控件、`90°` 尖角手绘粗糙 SVG、双重主导航、英文大写 `.eyebrow` 眉标与 `:nth-child` 乱刷色”等低质感通病）

## 目录

- [1. 全项目通用六大旗舰铁律（从 80 分好看迈向 95+ 分商业大作）](#1-全项目通用六大旗舰铁律从-80-分好看迈向-95-分商业大作)
- [2. 旗舰骨架 A：正交导航 + 双列底边齐平的 5 块式不对称无框 Bento 拓扑](#2-旗舰骨架-a正交导航--双列底边齐平的-5-块式不对称无框-bento-拓扑)
- [3. 旗舰骨架 B：非仪表盘生产力工具的微观丰富度、主从整行联动与次级页守恒](#3-旗舰骨架-b非仪表盘生产力工具的微观丰富度主从整行联动与次级页守恒)
- [4. 跨项目高精微组件规范（微缩卡片预览、防孤字断行、属性浮标与 1.6px SVG）](#4-跨项目高精微组件规范微缩卡片预览防孤字断行属性浮标与-16px-svg)

---

## 1. 全项目通用六大旗舰铁律（从 80 分好看迈向 95+ 分商业大作）

无论开发企业 SaaS、AI 效率软件、媒体/设计工作坊、电商应用还是跨端业务系统，编码前必须 100% 遵守以下六条通用铁律（均由 `scripts/audit_ui_code.py --strict` 机械硬拦截）：

1. **铁律一：正式上线生产视图契约 & 破旧立新防克隆（Anti-Sibling-Cloning）**
   - **正式视图与边界隔离**：交付物即最终给真实用户使用的生产级视图层；若项目宪章要求说明模拟/环境边界，**只能写入 `README.md` 或 `使用说明.md` 文档，严禁以任何句式进入 UI 像素**。
   - **严禁克隆历史旧原型换皮**：新建独立界面或重设计时，**严禁读取、抄袭同仓库旧版原型目录（`prototype* / demo* / 历史原型`）的 DOM/CSS/JS 骨架**，并强制消费导出的 `tokens.css` 语义变量（`token.unused-export` 硬拦截）。
2. **铁律二：正交单轨导航、左上角绝对清爽与动作去重（`architecture.duplicate-primary-nav` & `redundant-topleft-titlebar` 硬拦截！）**
   - **严禁左上角塞面包屑或冗余“软件名 / 界面名”顶栏**：① 一级与常规业务视图**全面禁止任何面包屑路径条**（`工作台 / 模块`、`aria-label="breadcrumb"`、`.breadcrumb`）；② **当左侧已有带品牌徽标的侧边导航轨（`.atelier-pill-rail`）时，右侧主画布左上角严禁再摆放 `.wordmark / .header-brand` 等软件名或界面名顶条**（应用身份已由侧轨顶部徽标与系统窗口承载，主画布顶栏左侧应直接放置全局胶囊搜索框/快速过滤胶囊，或省去顶栏直接进入 Bento 主卡片网格，绝不叠床架屋）！
   - **严禁同一组一级路由画两遍**：左轨切换一级业务模块（`data-page`）时，顶部胶囊坞只准用于当前页内二级视图/状态筛选（`data-view`）；若无二级视图，则只保留单一导航！同一视口内严禁摆放两个相同 `data-action` 的按钮。
3. **铁律三：多卡错落且“双列底边齐平”的 Bento 交响（Equal-Height Bento Symphony）**
   - 常规桌面与平板工作台拆分为 **4～6 个尺度错落的无框 Bento 模块**（告别左右两大长方框一刀切）；
   - **消灭右下悬空留白**：桌面双列 Bento 网格外层必须使用 `.atelier-bento-columns`（`align-items: stretch`），左右纵列均设为 `display: flex; flex-direction: column`，并让左列主列表卡与右列主预览舞台卡设置 `flex: 1` 自动吸收高度差，**使右下角独立的 `#161920` 深炭重心行动卡与左列卡片底边严丝合缝处在同一水平线上**！
4. **铁律四：全面清剿全大写英文 `.eyebrow` 双语复读眉标（`anti-slop.eyebrow-and-index-cliche` 硬拦截）**
   - 中文产品界面中，**严禁在每个中文主标题和卡片标题头顶各塞一行 `10px` 全大写英文翻译眉标**（如 `FORMAT SETTINGS / 本批设置`、`FILE QUEUE / 文件清单`、`DOCUMENT VIEW / 预览`）！直接用干净利落的中文标题配合右侧轻量计数胶囊或语义操作，彻底戒除 AI“伪洋气双语复读”口头禅。
5. **铁律五：多页面质感守恒、主从整行联动与真实类型语义色（拒绝次级 Tab 塌陷与 `:nth-child` 乱刷色）**
   - **次级 Tab 拒绝纯文字空大框**：切换到资产库/模板库/商品库等网格视图时，每张卡片上半部必须配备 **`.atelier-card-preview` 微缩视觉骨架预览区**（展示迷你表格网格、文档版面缩略或图形预览），绝不能退化成只有两行字的大白框；
   - **主从列表直觉联动**：凡“左列表 + 右预览舞台”布局，点击整行即可切换预览并高亮当前激活行（柔和主色微底 + 左侧或内嵌 `2px` 焦点边），且右侧舞台必须随当前选中对象的真实类型（文档版面 / 电子表格网格 / 图像画布）动态切换渲染形态；
   - **严禁用 `:nth-child` 伪随机刷徽章色（`craft.nth-child-random-color` 硬拦截）**：颜色必须严格绑定真实数据类型类名（如 `.is-doc` 靛蓝、`.is-sheet` 翠绿、`.is-pdf` 珊瑚橙、`.is-media` 柔紫），绝对禁止按行号循环给同一种格式乱涂不同颜色！
6. **铁律六：零原生表单/筛选控件 & 光学双色调高精图标（`craft.raw-native-control` & `crude-handdrawn-svg` 硬拦截）**
   - **全面消灭原生表单与筛选控件残留**：不仅禁止裸 `<select>`，同样**严禁 `<datalist>` / `<input list>`、原生 `<input type="date|time|color">` 系统弹窗，以及未声明 `appearance: none` 的原生直角灰框 `<input type="checkbox|radio">`**！框架工程一律调用 `shadcn/ui` / `HeroUI` / `PrimeVue·PrimeReact` 浮层组件；纯 HTML/CSS 一律使用 `.atelier-pill-select` + `.atelier-popover-menu` 圆角弹出菜单与 `.atelier-check` 自绘圆角矢量勾选框。
   - **告别手搓 `90°` 尖角粗糙 SVG**：框架工程按 [stack-adapters.md](stack-adapters.md) 接入 `Heroicons / Lucide / Phosphor (Duotone) / Fluent / Iconify` 官方包；单文件 HTML 必须使用带 `rx="2.5"` 或 `a 2 2` 圆弧与 **`fill-opacity="0.14"` 双色调填充层（`.atelier-icon-duotone`）** 的光学圆角图标（见下方 §4），严禁手编 `M5 4h10l4 4v12H5z` 尖角死板多边形；所有标题加 `.atelier-balanced-title`，滚动区加 `.atelier-thin-scroll`。

---

## 2. 旗舰骨架 A：正交导航 + 左上角清爽 + 双列底边齐平的 5 块式无框 Bento 拓扑

适用于资产管理、SaaS 协同中台、CRM、项目排期与综合商业套件（**左上角无面包屑、无重复软件名 `.wordmark`，左轨 `data-page` 与顶栏二级筛选 `data-view` 正交，双列 `align-items: stretch` 底边齐平**）：

```html
<div class="atelier-airy-canvas" style="min-height:100dvh;display:grid;grid-template-columns:60px minmax(0,1fr);gap:20px;">
  <!-- 一级主路由（data-page）：独立悬浮 60px 胶囊轨（顶部圆角双色调品牌 SVG + 一级模块 + 底部设置 SVG） -->
  <aside class="atelier-pill-rail" aria-label="一级功能导航">
    <!-- data-page="module-a" | "module-b" | "module-c" -->
  </aside>

  <div style="display:flex;flex-direction:column;gap:16px;min-width:0;">
    <!-- 顶部紧凑工具条：左侧全局胶囊检索框（绝不放面包屑或重复软件名/界面名！）+ 中央页内二级筛选胶囊（data-view）+ 右侧正交主行动 -->
    <header style="display:flex;align-items:center;justify-content:space-between;gap:16px;">
      <label class="atelier-pill-select" style="background:#ffffff;min-width:240px;">
        <!-- 1.6px 搜索 SVG + 无边框透明 input (Ctrl+K) -->
      </label>
      <nav class="atelier-floating-tabs" aria-label="当前视图筛选">
        <button type="button" data-view="all">全部项目</button>
        <button type="button" data-view="pending">待处理</button>
        <button type="button" data-view="done">已归档</button>
      </nav>
      <button type="button" class="atelier-lime-cta atelier-interactive">核心新建动作</button>
    </header>

    <!-- 双列等高伸展 Bento 矩阵（.atelier-bento-columns align-items:stretch，左右底边完美齐平！） -->
    <main class="atelier-bento-columns" style="flex:1;min-height:0;">
      <!-- 左纵列：上方核心摘要 + 微染磁贴组 / 下方 flex:1 自适应高度异构列表卡 -->
      <div style="display:flex;flex-direction:column;gap:16px;min-width:0;">
        <section class="atelier-airy-card"><!-- Block 1: 3 槽核心参数摘要或 90% 灰雾单柱聚光图（零大写英文眉标） --></section>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;"><!-- Block 2: 2 格不重复动作的 .atelier-pastel-tile --></div>
        <section class="atelier-airy-card" style="flex:1;display:flex;flex-direction:column;min-height:280px;">
          <div class="atelier-thin-scroll" style="flex:1;overflow-y:auto;"><!-- Block 3: 整行可点击高亮的多维语义色标列表 --></div>
        </section>
      </div>

      <!-- 右纵列：上方 flex:1 主视觉舞台卡自动吸收高度差 + 下方独立 #161920 深炭重心卡（与左列底边齐平！） -->
      <aside style="display:flex;flex-direction:column;gap:16px;min-width:0;">
        <section class="atelier-airy-card" style="flex:1;display:flex;flex-direction:column;"><!-- Block 4: 动态形态主预览舞台 --></section>
        <section class="atelier-contrast-anchor"><!-- Block 5: #161920 深炭重心行动卡 + 亮柠胶囊主按钮 --></section>
      </aside>
    </main>
  </div>
</div>
```

---

## 3. 旗舰骨架 B：非仪表盘生产力工具的微观丰富度、主从整行联动与次级页守恒

适用于批处理工具、媒体/设计工作坊、AI 编辑器与本地桌面效率软件：

1. **左中上 — 核心配置精要卡 + 正交微染动作磁贴组（Blocks 1 & 2）**：
   - 直接用纯净中文标题与 3 枚 `.atelier-soft-tray` 微参数槽展示生效配置；下方 2–3 格 `.atelier-pastel-tile` 各自承担**互不重复**的高频入口，标配 `.atelier-icon-well` 纯白圆角图标底托 + 右上 `↗` 角标。
2. **左中下 — 整行可激活的多维语义队列卡（Block 3，`flex: 1` + `.atelier-thin-scroll`）**：
   - 徽章色彩严格绑定真实数据类型（如 `.is-doc` 靛蓝 `#E5EEFF/#2454B5`、`.is-sheet` 翠绿 `#E0F6EC/#16794F`、`.is-pdf` 珊瑚橙 `#FFE9E7/#B8332A`、`.is-media` 柔紫 `#EEEAFE/#5B3CC4`，**严禁用 `:nth-child` 循环刷色**）；**点击整行即切换右侧预览并以柔和底色高亮当前激活行**。
3. **右上 — 动态多形态主视觉舞台卡（Block 4，`flex: 1` 吸收高度差，标题加 `.atelier-balanced-title`）**：
   - 舞台顶部 `.atelier-canvas-toolbar` 必须提供**真实可交互控件**（如 `前后对比`、`缩放 − 100% +`、`页/帧切换`）；舞台内部随选中对象类型动态渲染对应视觉形态（选文档渲染精致版面、选表格渲染结构化网格表头、选图片渲染画框尺寸比例），并辅以 `.atelier-inspector-chip` 属性浮标。
4. **右下 — 与左列底边齐平的 `#161920` 深炭重心行动卡（Block 5，`.atelier-contrast-anchor`）**。
5. **次级网格 Tab 质感守恒（如模板库 / 资产库 / 插件中心）**：
   - 网格中的每张卡片必须采用**“上半部 `.atelier-card-preview` 微缩视觉预览托盘（内绘迷你表格横纵线、迷你文档标题段落块或图形缩略）+ 下半部语义色标、标题与一键操作胶囊”**的双层构造，严禁退化成只有两行文字的空洞大白框。

---

## 4. 跨项目高精微组件规范（微缩卡片预览、防孤字断行、属性浮标与 1.6px SVG）

1. **次级页网格卡片微缩预览托盘（`.atelier-card-preview`）与标题均衡断行（`.atelier-balanced-title`）**：
   - 在资产库/模板库卡片顶部放置 `.atelier-card-preview` 呈现微缩内容纹理，保持与首页一致的器物丰富度；所有 `h1–h4` 及画布内标题添加 `.atelier-balanced-title`（`text-wrap: balance`），杜绝单字掉行。
2. **零原生表单/筛选套件（`.atelier-check` + `.atelier-pill-select` + `.atelier-popover-menu`）**：
   - 所有复选框/单选框统一添加 `class="atelier-check"`（内置 `appearance: none`、温润 `6px` 圆角与自定义矢量白色对勾，彻底替换 Windows 原生刺眼直角小方框）；
   - 所有下拉筛选器与排序器统一使用 `<button type="button" class="atelier-pill-select" aria-haspopup="listbox">` 搭配 `.atelier-popover-menu` 无框圆角浮层菜单（零 `<select>`、零 `<datalist>`、零原生日期弹窗）。
3. **Phosphor / Fluent 级光学圆角双色调（Duotone）标准 `<svg>` Symbol 模板（单文件零构建专用）**：
   - 工程项目直接安装 `lucide-react` / `@heroicons/react` / `@phosphor-icons/react` / `@iconify/react`；单文件 HTML 必须采用以下带 `rx` / `a 2 2` 圆角弧度与 **`.atelier-icon-duotone`（`14%` 柔和体积填充层 + `1.7px` 圆角描边层）** 的高精几何路径，严禁手编直角折线：
   - **双色调文件夹**：`<path class="atelier-icon-duotone" d="M3 8a2 2 0 0 1 2-2h4.2a2 2 0 0 1 1.4.58l1.4 1.42H19a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8z"/><path d="M3 8a2 2 0 0 1 2-2h4.2a2 2 0 0 1 1.4.58l1.4 1.42H19a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8z"/>`
   - **双色调文档**：`<rect class="atelier-icon-duotone" x="5" y="3" width="14" height="18" rx="2.5"/><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M9 9h6M9 13h6M9 17h4"/>`
   - **双色调打印机**：`<rect class="atelier-icon-duotone" x="4" y="8" width="16" height="8" rx="2.5"/><path d="M7 8V5a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 17 5v3"/><path d="M6 16H5.5A1.5 1.5 0 0 1 4 14.5v-4A2.5 2.5 0 0 1 6.5 8h11A2.5 2.5 0 0 1 20 10.5v4a1.5 1.5 0 0 1-1.5 1.5H18"/><rect x="7" y="13.5" width="10" height="7" rx="1.5"/>`
   - **双色调 Bento 矩阵**：`<rect class="atelier-icon-duotone" x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect class="atelier-icon-duotone" x="13.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>`
   - **筛选漏斗（替代原生筛选器图标）**：`<path class="atelier-icon-duotone" d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 19.7 6.4L14 13v5.2a1 1 0 0 1-1.45.9l-2-1a1 1 0 0 1-.55-.9V13L4.3 6.4A1.5 1.5 0 0 1 4 5.5z"/><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 19.7 6.4L14 13v5.2a1 1 0 0 1-1.45.9l-2-1a1 1 0 0 1-.55-.9V13L4.3 6.4A1.5 1.5 0 0 1 4 5.5z"/>`
