# 多技术栈、开源 UI 组件库与 Icon 光学图标选型适配手册

> 上级入口：[SKILL.md](../SKILL.md)（在 `init` 立规与 `build` 新建构建中确定技术栈时读取对应章节；**严禁在有成熟生态可用时手搓原生 `<select>` / 原生方框复选框或凭记忆瞎编 `90°` 尖角粗糙 `<svg>` 路径**）

## 目录

- [1. 开源 UI 组件库选型决策矩阵（7 大主流库特点、适用边界与授权红线）](#1-开源-ui-组件库选型决策矩阵7-大主流库特点适用边界与授权红线)
- [2. 开源 Icon 图标体系光学选型矩阵（12 大图标集特点、精致度法则与合规要点）](#2-开源-icon-图标体系光学选型矩阵12-大图标集特点精致度法则与合规要点)
- [3. 现代 Web 与桌面容器落地规范（React / Vue / Tailwind / Electron / Tauri）](#3-现代-web-与桌面容器落地规范react--vue--tailwind--electron--tauri)
- [4. 跨平台移动、小程序与原生准则对齐（Flutter / RN / Apple HIG / Material 3）](#4-跨平台移动小程序与原生准则对齐flutter--rn--apple-hig--material-3)

---

## 1. 开源 UI 组件库选型决策矩阵（7 大主流库特点、适用边界与授权红线）

不同产品形态对“高定视觉自由度、复杂数据表格吞吐力、动效表现力、包体积与商业授权”的要求截然不同。新建或重构项目时，按以下决策表精准选型，**绝不盲目一套组件库打天下，也绝不在组件库已有成熟浮层组件（Select / Popover / Combobox / DatePicker / Checkbox）时退回浏览器丑陋原生控件**：

| 组件库（生态） | 核心架构与设计基因 | 最佳发力场景（什么时候该用它） | 与 Atelier 设计令牌融合策略 & 避坑/授权红线 |
| --- | --- | --- | --- |
| **`shadcn/ui`**<br>（React · Radix + Tailwind） | **源码拷入模式（Copy-Paste Ownership）**：无黑盒 npm 样式锁定，底层由 Radix UI 接管焦点陷阱、键盘方向键与 ARIA 无障碍，表层纯 Tailwind。 | **新 React 项目默认首选**、高定桌面客户端（Electron/Tauri）、AI 原生工作台、需要 100% 定制无框 Bento 与独特品牌视觉的产品。 | 直接将 `export_tokens.py` 导出的语义变量映射至 CSS 变量层；所有下拉筛选一律用其 `Select / Popover + Command`，彻底消灭原生表单控件。 |
| **★ `HeroUI`**<br>（原 NextUI · React + Tailwind） | **Adobe React Aria 无障碍底座 + Tailwind + 内置物理弹簧微动效**，组件内部已精细切分 `"use client"`，对 **React Server Components (RSC)** 极度友好。 | **C 端消费级应用、现代高颜值 SaaS、创作者工具与品牌营销落地页**（追求开箱即用的毛玻璃浮层、丝滑按压回弹与精致下拉/弹窗过渡）。 | 关闭过度花哨的彩虹阴影，注入 Atelier 清透色板与 `20px–24px` 圆角令牌；在需要强视觉呼吸感与流畅动效的 React 项目中表现优于传统后台库。 |
| **★ `PrimeVue` / `PrimeReact`**<br>（Vue / React 旗舰） | **三层动态设计令牌（Primitive → Semantic → Component，内置 Aura/Lara/Nora 预设）**，同时支持 **Unstyled 无样式模式 + `tailwindcss-primeui` 插件 + `pt`（Pass-Through）节点透传定制**。 | **复杂中大型企业后台、重度数据网格（虚拟滚动 DataGrid、树表、行内编辑、冻结列、复杂多维列筛选器）与多主题实时切换系统**（Vue 复杂中后台头号主力）。 | **★ 授权合规必查红线**：Prime 生态新主版本（如 PrimeVue v5+ 演进线）已从纯 MIT 转向 **PrimeUI 分级许可**（旧 MIT 版本永久保留 MIT 但停止更新；新版 Community 免费许可仅限个人、非商业开源及满足严格人数/营收上限的小微组织，商业团队超限须按前端席位采购 Commercial / Site 许可，低代码/SDK 分发须 OEM 许可——**商业交付前必须向用户核对版本与授权条款**）。 |
| **★ `daisyUI`**<br>（纯 CSS · Tailwind 插件层） | **零 JS 运行时的纯 CSS 语义类名插件**（用 `btn / dropdown / modal / toggle` 替代几十个冗长 Tailwind 原子类名，DOM 类名体积减少约 80%），基于 CSS 变量/OKLCH 支持多主题秒切。 | **快速高保真交付、单文件/轻量多页应用、非 React/Vue 栈（Svelte / Astro / HTMX / Blade）**，或讨厌满屏超长 Tailwind 类名串的项目。 | 在 `@theme` / 主题配置中覆写 `--color-base-100/200`、`--radius-box` 对齐 Atelier 无框 Bento 标尺；注意涉及复杂键盘无障碍下拉时需配合轻量 JS 焦点管理。 |
| **`Ant Design`**<br>（React / Vue · 阿里出品） | 国内 ToB 生态组件覆盖最广（复杂级联 Cascader、树选择 TreeSelect、穿梭框、高级表单联动与中文日期区间完备），v5+ 采用 CSS-in-JS Design Token。 | **大型传统企业 ERP / OA / 政务审批 / 供应链中后台**（业务表单极度复杂、团队追求开箱即用的全套企业组件）。 | **必做去模板化改造**：必须通过 `ConfigProvider` 覆写 `colorPrimary`、`borderRadius`、`colorBgContainer` 与极浅漫射阴影，剥离一眼雷同的默认 `#1677FF`“阿里蓝 + 1px 灰框”既视感。 |
| **`MUI` + `MUI X`**<br>（React · Material Design） | 全球企业级生态广度标杆，**MUI X** 提供商业级重型 Data Grid、复杂日期时间范围选择器与排期树图。 | **出海/国际化企业平台、Google Material 3 设计语言产品、需要重度排期日历与海量行列电子表格的系统**。 | 默认带有明显的 Android 涟漪（Ripple）与浓重多层海拔阴影；定制时建议关闭全局浓重 `elevation` 阴影并调窄桌面端控件内边距。 |

---

## 2. 开源 Icon 图标体系光学选型矩阵（12 大图标集特点、精致度法则与合规要点）

**为什么禁止大模型“凭记忆手搓 `<svg>` 折线坐标”？**
大模型徒手编造的 `<path d="M3 6h7l2 2h9v11H3z"/>` 往往是 `90°` 尖角直角框、缺乏视觉重心补偿（Optical Balance）与圆角弧度（`a 2 2` / `rx="2"`），放到高定界面里会瞬间拉垮精致度。**在工程项目中必须接入标准图标包；在零构建单文件 HTML 中也必须通过 Iconify 或标准光学圆角双色调（Duotone）SVG Symbol 注入**。

| 图标库 | 规模与开源许可 | 光学基因与独门强项 | 精确适用场景 & 选型边界提醒 |
| --- | --- | --- | --- |
| **★ `Heroicons`** | 316 个 · **MIT** | Tailwind 官方出品，**四档独立手工校准光学网格**：`24px Outline`（`1.5px` 描边，主导航/空状态）、`24px Solid`、`20px Mini`（按钮与胶囊菜单首选，比硬缩 24px 锐利清晰）、`16px Micro`（紧凑徽标/表头）。 | **Tailwind 项目高频通用 UI 控件首选**。**★ 选型边界**：官方已冻结新图标扩充（仅修 Bug），316 个仅够通用动作；**一旦业务需要行业专属图标，整项目直接选用 Lucide 或 Tabler，严禁同屏混搭不同线宽风格的图标集**！ |
| **`Lucide`** | 1600+ · **ISC** | Feather 社区演进分支，全框架 Tree-shaking 支持最完善，`24×24` 网格 + `2px`（桌面推荐调至 `1.6px–1.75px`）温润 `2px` 圆角几何，与 `shadcn/ui` 官方标配。 | **现代 SaaS、AI 效率工具与跨框架新项目最稳妥的通用主力**。 |
| **`Tabler Icons`** | 6000+ · **MIT** | 免费开源 SVG 中体量最庞大且画风高度统一的圆角线性图标集（`24×24`、`2px` 描边），几乎涵盖所有冷门垂直行业概念。 | **功能模块极多、包含大量专业垂直概念（文件格式、拓扑、设备、金融、医疗）的中大型系统**。 |
| **`Phosphor Icons`** | 9000+ · **MIT** | **灵活性天花板：每个图标均拥有 6 种字重（`Thin / Light / Regular / Bold / Fill / Duotone`）**。 | **强烈推荐用于拉高 Bento 磁贴与侧边导航精致度**：常态导航用 `Regular`，激活态切 `Fill`，彩色功能磁贴用 **`Duotone`（`15%` 柔和半透明填充层 + 清晰描边层）**，瞬间拉开层次！ |
| **★ `Font Awesome`** | 免费 2000+ · **CC BY 4.0 + MIT** | 行业经典标杆，**内置原生动效工具类（`fa-spin / fa-pulse / fa-beat-fade`）、图标叠加（Stacking）与计数器徽标**，兼具常用品牌图标。 | **需要加载/同步动态状态图标、叠层复合图标或传统 Web 模板快速接入**。**★ 合规提醒**：免费版图标图形为 **CC BY 4.0**、代码为 **MIT**，打包保留文件内原始版权注释即自动满足合规署名。 |
| **`Fluent System Icons`** | 4000+ · **MIT** | Microsoft 官方出品，`Regular / Filled` 成对，圆角温润考究，天然具备正统现代 Windows 11 与 Office 生产力套件的器物感。 | **Windows 桌面客户端、文档/表格/办公自动化工具、企业生产力套件首选**。 |
| **`Remix Icon`** | 3000+ · **Apache 2.0** | 国产精品中性风格，所有图标严格按 `line`（线性）与 `fill`（面性）1:1 成对设计，`24×24` 像素对齐极佳，与中文黑体视觉粗细平衡极好。 | **中文桌面与移动全场景产品、需要“未选中线性 ↔ 选中面性”无缝切换的导航栏**。 |
| **`Simple Icons`** | 3400+ · **CC0** | 全球最全的软件、云服务、社交平台、支付渠道与硬件**品牌官方纯单色 SVG Logo 库**，CC0 零限制商用。 | **第三方登录、导出目标平台、集成插件市场、支付渠道与技术栈徽章**（严禁手画变形的品牌 Logo！）。 |
| **`Ionicons`** | 1300+ · **MIT** | Ionic 团队出品，每个图标贴心提供 **`outline`（iOS 风格）、`filled`、`sharp`（硬朗直角）** 三种变体。 | **移动端 H5、混合 App（Capacitor/Ionic）与追求 iOS 轻盈纤细感的消费级应用**。 |
| **`Material Symbols`** | 2500+ · **Apache 2.0** | Google 新一代**可变字体图标（Variable Font）**，支持 `FILL`（0→1 填充动画）、`wght`（100–700 字重）、`GRAD` 与 `opsz`（20–48px 光学尺寸）四轴丝滑过渡。 | **Android 原生风应用、`MUI` 项目、需要点击瞬间从空心平滑过渡到实心微动效的交互按钮**。 |
| **`Octicons`** | 200+ · **MIT** | GitHub Primer 设计系统官方出品，针对 `16px` 与 `24px` 单独优化，分支、PR、Commit、终端、Diff 语义极其精准。 | **开发者工具、代码托管、AI 编程 IDE 插件、DevOps 运维控制台**。 |
| **`Iconify`** | 200+ 图标集 / 30 万+ · **MIT** | **跨生态超级聚合器**：用统一组件/Web Component（`<iconify-icon>` 或 `@iconify/react` / `@iconify/vue` / Tailwind 插件）按需加载上述所有开源图标集的真实官方 SVG。 | **需要跨库检索（https://icon-sets.iconify.design）或单文件/多框架项目中零体积浪费地调用官方标准 SVG**（注意：即便通过 Iconify 调用，同一项目也应锁定 `lucide:*` 或 `ph:*` 单一前缀以保证画风统一！）。 |

### 图标精致度工程三铁律（告别廉价简笔画）
1. **光学尺寸匹配（Optical Sizing）**：`16px` 紧凑标签/表头用 `16px Micro / 1.75px` 粗描边或实心面性图标（防止缩太小发虚）；`20px` 按钮与胶囊下拉用 `20px Mini` 或 `18px–20px` `1.6px` 描边；`24px–28px` 彩色磁贴底托（`.atelier-icon-well`）内优先采用 **双色调（Duotone：`fill-opacity: 0.14` 柔底填充 + `1.75px` 圆角实线描边）**，瞬间建立大厂级立体层次。
2. **禁止尖角直角手绘多边形**：所有容器、文档、文件夹、设备图标必须具备圆润倒角（`<rect rx="2.5">` 或 `a 2 2` 圆弧，`stroke-linecap="round" stroke-linejoin="round"`），严禁手搓 `M5 4h10l4 4v12H5z` 这类 `90°` 尖刺死板折线（已由 `audit_ui_code.py` `craft.crude-handdrawn-svg` 静态拦截）。
3. **同屏单一家族守恒**：一个项目只锁定 **1 套功能图标库**（如 `Phosphor` 或 `Fluent` 或 `Lucide`）+ 可选 **1 套品牌 Logo 库（`Simple Icons`）**，严禁把圆头 `Lucide`、尖角 `Sharp` 与手绘杂线混在同一栏里。

---

## 3. 现代 Web 与桌面容器落地规范（React / Vue / Tailwind / Electron / Tauri）

### 令牌注入与彻底根除浏览器原生表单控件
- 用 `scripts/export_tokens.py --format css` 生成语义 CSS 变量（`--bg-canvas`、`--text-primary`、`--border-subtle` 等）在全局入口统一挂载，组件层一律消费语义变量而非硬写 `bg-indigo-600`。
- **全面接管所有下拉框、筛选器与复选/单选控件（Zero Raw Native Form Controls）**：
  - **严禁使用**：裸 `<select>`、`<datalist>` / `<input list="...">`、浏览器原生 `<input type="date" | "time" | "color">` 弹窗，以及未声明 `appearance: none` 的默认方框 `<input type="checkbox" | "radio">`（哪怕加了 `accent-color`，在 Windows 下依然是生硬刺眼的直角灰框，与 `20px+` 圆角 Bento 严重割裂，均由 `audit_ui_code.py` 硬报错拦截）！
  - **标准替代方案**：在框架项目中直接调用 `shadcn/ui`、`HeroUI` 或 `PrimeVue/PrimeReact` 的 `Select / Popover / Listbox / Checkbox / DatePicker`；在纯 HTML/CSS 轻量项目中统一使用 `.atelier-pill-select` 圆角弹出浮层、`.atelier-segmented` 胶囊分段筛选器与 `.atelier-check`（`appearance: none` 自绘圆角矢量勾选框）。

### Electron / Tauri 桌面壳专项要点
- **窗口拖拽与左上角清爽铁律**：自定义无边框顶栏设置 `-webkit-app-region: drag`（控件设 `no-drag`）；**当左侧已有带品牌徽标的侧边导航轨（`.atelier-pill-rail`）时，右侧主画布左上角严禁再重复堆砌面包屑（`工作台 / 模块`）或冗余的“软件名称 Wordmark 顶条”**，避免与系统标题栏及下方视图主标题形成三层叠床架屋。
- **桌面原生克制**：禁用页面橡皮筋滚动（`overscroll-behavior: none`），内部滚动容器统一挂载 `.atelier-thin-scroll` 细滚动条；支持 `prefers-color-scheme` 与 `prefers-reduced-motion`。

---

## 4. 跨平台移动、小程序与原生准则对齐（Flutter / RN / Apple HIG / Material 3）

运行 `scripts/export_tokens.py --format client` 可直接获取两套客户端的主题常量代码骨架。

### Flutter 工程落地规范
- **主题架构**：通过 `ThemeData` + 自定义 `ThemeExtension<AtelierColors>` 管理亮色与暗色两套语义色板，禁止在业务 Widget 树里硬编码 `Colors.black` 或 `Colors.deepPurple`。
- **中英混排与数字对齐**：在 `TextStyle` 中统一设置中文舒适行高 `height: 1.65`（桌面端 `1.5`），并在所有金额、计数器、表格数字样式上声明 `fontFeatures: const [FontFeature.tabularFigures()]`。
- **触控与安全区**：页面主体使用 `SafeArea`（底部长列表采用 `ListView(..., padding: EdgeInsets.only(bottom: MediaQuery.paddingOf(context).bottom + 16))` 让列表内容可滚过安全区而非被生硬截断）；紧凑小图标使用 `IconButton` 默认最小约束（`48×48` 逻辑像素）确保热区达标；列表与弹层交互遵循目标平台物理弹性（iOS `BouncingScrollPhysics` / Android `ClampingScrollPhysics`）。

### React Native / Expo 工程落地规范
- **样式与布局**：使用 `StyleSheet.create` 或主题 Hook 消费 `atelierTheme` 中的 `light / dark / geometry` 常量；外层使用 `react-native-safe-area-context` 的 `useSafeAreaInsets()` 精确注入顶底安全内边距，不盲目用过时的顶层容器切割底部背景。
- **触控体验**：交互按钮优先采用 `Pressable`，为小尺寸图标按钮配置 `hitSlop={10}` 补足 `44×44pt` 触控热区，并在 `style={({ pressed }) => ...}` 中提供轻微透明度或 `transform: [{ scale: 0.98 }]` 的按压触感反馈；数字文本添加 `fontVariant: ['tabular-nums']`。

---

### 微信小程序与移动端轻量容器

- **尺寸单位与标尺换算**：以 `750rpx` 设计基准宽度对齐 `375pt` 逻辑视口（即 `1pt ≈ 2rpx`）。空间步进标尺严格按 `8rpx / 16rpx / 24rpx / 32rpx / 48rpx` 递增，杜绝 `26rpx`、`37rpx` 等非标随机值；最小独立可点热区不小于 **`88×88rpx`**。
- **自定义导航栏与胶囊避让**：启用自定义顶部导航时，必须通过 `wx.getMenuButtonBoundingClientRect()` 与窗口信息动态计算状态栏高度及右上角官方胶囊按钮的占空边界，严禁将搜索框或操作图标写死在右上角与微信原生胶囊重叠。
- **底部安全区与分包轻量图标**：底部固定结算栏/提交栏添加 `padding-bottom: calc(16rpx + env(safe-area-inset-bottom))`；图标优先使用内联洁净 SVG 背景或统一矢量字体图标，严禁用 Emoji 应付商业小程序功能入口。

---

### 原生平台人机界面准则对齐（Apple HIG & Material 3）

当项目明确面向单一原生生态或追求极致平台原生融合感时，按以下核心特征校准：

| 设计维度 | Apple 生态（iOS / iPadOS / macOS HIG） | Android / Material 3 生态 |
| --- | --- | --- |
| **导航与层级结构** | iOS 偏好底部半透明背景模糊标签栏 + 大标题滚动收起导航栏 + 从右滑入层级与底部卡片抽屉；macOS 偏好左侧通高侧边栏（Source List）+ 顶部简洁工具栏。 | 移动端采用底部 Navigation Bar（3–5 项胶囊指示器）、Top App Bar 与明确主动作的右下角/底部扩展按钮（FAB，仅在确有单一高频创建动作时使用，不滥用）。 |
| **材质与表面区分** | 克制的分层半透明材质（Material Blur）仅用于悬浮导航栏、侧边栏或上下文菜单，主内容区保持纯净实底以确保长时阅读清晰度；分割线极细（`0.5pt–1pt`）。 | 依靠色调表面高度（Surface Container Lowest → Highest）的微妙底色阶差替代传统浓重投影来表达层级高低，配合温和圆角（`12dp–16dp`）。 |
| **反馈与无障碍** | 遵循系统动态字号缩放（Dynamic Type）、高对比度模式与轻触觉反馈（Haptics）节奏；破坏性动作（删除/清空）显式标红并置于操作表底部二次确认。 | 所有可点表面提供边界清晰的涟漪/按压状态层（State Layer，透明度 8%–12%），满足 `48×48dp` 触控目标与 `4.5:1` 文本对比度基线。 |
