# 黄金现代 Bento 骨架、恒定视口壳层与旗舰细节契约（v2.5.0 · 专用于 `frosted-airy` / `Module B` 生产力与协同蓝图）

> 上级入口：[SKILL.md](../SKILL.md)（**适用边界声明**：本手册中的 4～6 卡无框 Bento 与 `#161920` 深色重心卡专为 **`frosted-airy` 现代桌面/平板生产力工作台与协同套件**设计；当 `resolve_blueprint.py` 路由至瑞士单功能 `precision-tool`、高密度监控指挥舱 `dense-cockpit`、报刊/静奢画册 `editorial-narrative`、深空舞台 `immersive-void`、硬件 `industrial-hud` 或复古 `retro-nostalgic` 时，请遵循 [craft-recipes.md](craft-recipes.md) 对应行业范式，**切勿将所有软件硬套成同一种 Bento 模板**）

## 目录

- [1. 全项目通用六大旗舰铁律（从 80 分好看迈向 95+ 分商业大作）](#1-全项目通用六大旗舰铁律从-80-分好看迈向-95-分商业大作)
- [2. 旗舰骨架 A：正交导航 + 双列底边齐平的 5 块式不对称无框 Bento 拓扑](#2-旗舰骨架-a正交导航--双列底边齐平的-5-块式不对称无框-bento-拓扑)
- [3. 旗舰骨架 B：非仪表盘生产力工具的微观丰富度、主从整行联动与次级页守恒](#3-旗舰骨架-b非仪表盘生产力工具的微观丰富度主从整行联动与次级页守恒)
- [4. 跨项目高精微组件规范（微缩卡片预览、防孤字断行、属性浮标与 1.6px SVG）](#4-跨项目高精微组件规范微缩卡片预览防孤字断行属性浮标与-16px-svg)

---

## 1. 全项目通用六大旗舰铁律（从 80 分好看迈向 95+ 分商业大作）

无论开发企业 SaaS、AI 效率软件、媒体/设计工作坊、电商应用还是跨端业务系统，编码前必须 100% 遵守以下六条通用铁律（均由 `scripts/audit_ui_code.py --strict` 机械硬拦截）：

1. **铁律一：生产视图模式 vs 沙盒原型模式分流 & 破旧立新防克隆（Anti-Sibling-Cloning）**
   - **`production` 生产视图模式（默认，供研发落地与正式客户端交付）**：界面像素 100% 对齐正式商用软件，严禁拼贴“设计评审版 / 虚构材料 / 交互练习 / TEST-001”等元免责标语（环境与模拟边界写入 `README.md` 或 `使用说明.md`）；若打印、支付或外设尚未就绪，使用真实产品的“设备离线 / 待核对出纸”状态胶囊表达，绝不伪造已实际完成。
   - **`prototype` 沙盒原型模式（用户明确要求产出外部独立试用沙盒且涉及打印/支付/文件风险操作时，配合 `audit_ui_code.py --mode prototype` 启用）**：允许使用克制的状态提示条如实告知“沙盒预览 · 未连接实体打印/支付通道”，防止试用者误判执行结果（依然严禁 `TEST-001` 假乱码编号与粗糙线框占位）。
   - **严禁克隆历史旧原型换皮**：新建独立界面或重设计时，**严禁读取、抄袭同仓库旧版原型目录（`prototype* / demo* / 历史原型`）的 DOM/CSS/JS 骨架**，并强制消费导出的 `tokens.css` 语义变量（`token.unused-export` 硬拦截）。
2. **铁律二：正交单轨导航、面包屑按深度分级与左上角清爽**
   - **扁平一级视图零假面包屑、深层目录按需启用**：一级业务模块页**严禁在左上角机械拼接 `工作空间 / 模块`、`首页 / 模块` 伪层级面包屑**；但当用户真正钻入 **3 层以上深文件夹树、多级知识库文档或子标段目录**时，允许在内容卡内使用标准可访问路径导航（`nav[aria-label="目录路径"]`）；当左侧已有带品牌徽标的侧边导航轨（`.atelier-pill-rail`）时，主画布顶栏左上角**严禁再重复摆放 `.wordmark / .header-brand` 软件名顶条**。
   - **严禁同一组一级路由画两遍**：左轨切换一级业务模块（`data-page`）时，顶部胶囊坞只准用于当前页内二级视图/状态筛选（`data-view`）；若无二级视图，则只保留单一导航！同一视口内严禁摆放两个相同 `data-action` 的按钮。
3. **铁律三：桌面刚性恒定视口壳层 & 双列底边齐平的 Bento 交响（拒绝外框随内容忽长忽短 `layout.unlocked-desktop-shell`！）**
   - **为什么软件切页或增删列表会“忽长忽短、上下乱跳”**：因为在桌面应用壳体上错误使用了 `min-height: 100dvh` 并在 Flex 子项写了四向 `margin: auto`！这会导致列表只有 3 项或切到网格页时外框缩水悬空，列表 10 项时又把整个窗口和侧边胶囊轨一起撑长！
   - **桌面客户端恒定窗口铁律**：桌面态（`>= 1024px`）根壳体必须采用 **`.atelier-desktop-shell`（锁定 `height: 100dvh; overflow: hidden;`，水平居中只能用 `margin: 0 auto`，严禁四向 `margin: auto`！）**；左侧胶囊轨与右侧主工作区均恒定 `height: 100%`，所有一级 Tab 页面统一撑满主工作区 `flex: 1; min-height: 0;`，**仅允许在卡片内部的列表或网格容器（`.atelier-thin-scroll`）产生局部滚动**——无论数据是 1 条还是 100 条、无论切换到哪个页面，软件外框与侧边栏尺寸 100% 纹丝不动！
   - **双列底边齐平**：桌面双列 Bento 外层使用 `.atelier-bento-columns`（`align-items: stretch`），左右纵列均设 `display: flex; flex-direction: column`，让主列表卡与主预览舞台卡设 `flex: 1` 自动吸收高度差，使右下 `#161920` 深炭重心卡与左列底边严丝合缝齐平。
4. **铁律四：全面清剿全大写英文 `.eyebrow` 双语复读眉标（`anti-slop.eyebrow-and-index-cliche` 硬拦截）**
   - 中文产品界面中，**严禁在每个中文主标题和卡片标题头顶各塞一行 `10px` 全大写英文翻译眉标**（如 `FORMAT SETTINGS / 本批设置`、`FILE QUEUE / 文件清单`、`DOCUMENT VIEW / 预览`）！直接用干净利落的中文标题配合右侧轻量计数胶囊或语义操作，彻底戒除 AI“伪洋气双语复读”口头禅。
5. **铁律五：多页面质感守恒、主从整行联动与真实类型语义色（拒绝次级 Tab 塌陷与 `:nth-child` 乱刷色）**
   - **次级 Tab 拒绝纯文字空大框**：切换到资产库/模板库/商品库等网格视图时，每张卡片上半部必须配备 **`.atelier-card-preview` 微缩视觉骨架预览区**（展示迷你表格网格、文档版面缩略或图形预览），绝不能退化成只有两行字的大白框；
   - **主从列表无左色条纯净选中态（`craft.left-accent-stripe` 硬拦截）**：凡列表激活行、导航选中项或提示卡，点击整行切换预览时统一使用 **`.atelier-active-row`（整块圆角行均匀柔和微底色或纯白浮起浅柔影 + 可选四周均匀 `inset 0 0 0 1px` 极细微环）**，**绝对禁止在圆角行左侧加 `border-left: 3px solid` 或 `box-shadow: inset 3px 0` 单侧色块竖条**（在圆角上会畸变成难看的月牙弯钩）！
   - **严禁用 `:nth-child` 伪随机刷徽章色（`craft.nth-child-random-color` 硬拦截）**：颜色必须严格绑定真实数据类型类名（如 `.is-doc` 靛蓝、`.is-sheet` 翠绿、`.is-pdf` 珊瑚橙、`.is-media` 柔紫），绝对禁止按行号循环给同一种格式乱涂不同颜色！
6. **铁律六：强制光学矢量图标、中轴线像素对齐 & 零原生表单控件**
   - **严禁删光图标退化为纯文字界面（`craft.missing-vector-icons` 硬拦截）**：侧边胶囊导航轨（`.atelier-pill-rail`）、品牌徽标与画布控制按钮**每一项都必须配备精致光学 `<svg>` 或标准开源图标组件**；绝对禁止为偷懒而删掉 `<svg>`，更禁止拿单个汉字/字母（`<div class="brand">文</div>`）或全角符号（`＋ / − / ‹ / ›`）冒充图标！
   - **复选框与文字中轴线严格对齐（`craft.unaligned-check-label` 硬拦截）**：一切包裹 `.atelier-check` 的 `<label>`、图标+文字按钮与工具栏操作行，**自身必须添加 `.atelier-check-label`（`display: inline-flex; align-items: center; gap: 8px; line-height: 1.2`）**，严禁把 `18×18px` 复选框裸塞进普通行内 `<label>` 导致复选框上飘、汉字下沉错位！
   - **零原生下拉与筛选控件**：禁用裸 `<select>`、`<datalist>`、原生 `date/color` 弹窗及未重置直角灰框 `checkbox/radio`；标题加 `.atelier-balanced-title`，滚动区加 `.atelier-thin-scroll`。

---

## 2. 旗舰骨架 A：恒定视口壳层 + 正交导航 + 左上角清爽 + 双列等高 Bento 拓扑

适用于全场景桌面客户端与 Web 工作台（**外层 `.atelier-desktop-shell` 刚性锁定 `height: 100dvh; overflow: hidden` 绝不随内容忽长忽短；侧轨必带圆角双色调 `<svg>` 图标；左上角无面包屑与重复软件名；列表激活行零左侧月牙色条**）：

```html
<div class="atelier-airy-canvas atelier-desktop-shell" style="display:grid;grid-template-columns:64px minmax(0,1fr);gap:20px;">
  <!-- 一级主路由（data-page）：恒定高度 64px 悬浮胶囊轨（每一项必配圆角双色调 SVG 图标，严禁纯文字或单字汉字 Logo！） -->
  <aside class="atelier-pill-rail" style="height:100%;" aria-label="一级功能导航">
    <!-- 顶部品牌几何 SVG + data-page 模块 SVG 按钮组 + margin-top:auto 底部设置 SVG -->
  </aside>

  <!-- 主工作区：刚性锁定 height:100% + min-height:0 + margin:0 auto（严禁写四向 margin:auto 导致垂直上下跳动！） -->
  <div style="height:100%;min-height:0;min-width:0;width:100%;max-width:1560px;margin:0 auto;display:flex;flex-direction:column;gap:16px;">
    <!-- 顶部固定高度紧凑栏（flex:none）：左全局胶囊检索框 + 中页内二级筛选（data-view）+ 右正交主行动 -->
    <header style="flex:none;display:flex;align-items:center;justify-content:space-between;gap:16px;">
      <label class="atelier-pill-select" style="background:#ffffff;min-width:240px;">
        <!-- 1.6px 搜索 SVG + 无边框透明 input -->
      </label>
      <nav class="atelier-floating-tabs" aria-label="当前视图筛选">
        <button type="button" data-view="all">全部项目</button>
        <button type="button" data-view="pending">待处理</button>
        <button type="button" data-view="done">已归档</button>
      </nav>
      <button type="button" class="atelier-lime-cta atelier-interactive">核心新建动作</button>
    </header>

    <!-- 双列等高伸展 Bento 矩阵（flex:1; min-height:0 撑满剩余固定高度，切任何 Tab 外框尺寸恒定不变！） -->
    <main class="atelier-bento-columns" style="flex:1;min-height:0;">
      <!-- 左纵列：上方固定卡片 + 下方 flex:1; min-height:0 内部独立滚动列表卡 -->
      <div style="display:flex;flex-direction:column;gap:16px;min-width:0;min-height:0;">
        <section class="atelier-airy-card" style="flex:none;"><!-- Block 1: 3 槽核心参数摘要 --></section>
        <div style="flex:none;display:grid;grid-template-columns:1fr 1fr;gap:12px;"><!-- Block 2: .atelier-pastel-tile --></div>
        <section class="atelier-airy-card" style="flex:1;min-height:0;display:flex;flex-direction:column;">
          <!-- 工具栏复选框必须用 .atelier-check-label 实现中轴线像素级对齐 -->
          <div style="flex:none;display:flex;align-items:center;gap:12px;">
            <label class="atelier-check-label"><input type="checkbox" class="atelier-check"><span>全选</span></label>
          </div>
          <!-- 仅在此处内部滚动！激活行用 .atelier-active-row 均匀微底色，严禁左侧月牙色块条 -->
          <div class="atelier-thin-scroll" style="flex:1;min-height:0;overflow-y:auto;"><!-- Block 3 --></div>
        </section>
      </div>

      <!-- 右纵列：上方 flex:1; min-height:0 主视觉舞台卡 + 下方固定 #161920 深炭重心卡（底边与左列 100% 齐平！） -->
      <aside style="display:flex;flex-direction:column;gap:16px;min-width:0;min-height:0;">
        <section class="atelier-airy-card" style="flex:1;min-height:0;display:flex;flex-direction:column;"><!-- Block 4 --></section>
        <section class="atelier-contrast-anchor" style="flex:none;"><!-- Block 5 --></section>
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
