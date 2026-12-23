# 多技术栈与原生平台设计适配映射手册

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建中确定具体技术栈后，仅按需读取本文件中对应的技术栈章节）

## 目录

- [1. 现代 Web 与桌面容器栈（React / Vue / Tailwind / Electron / Tauri）](#1-现代-web-与桌面容器栈react--vue--tailwind--electron--tauri)
- [2. 跨平台移动与客户端栈（Flutter / React Native）](#2-跨平台移动与客户端栈flutter--react-native)
- [3. 微信小程序与移动端轻量容器](#3-微信小程序与移动端轻量容器)
- [4. 原生平台人机界面准则对齐（Apple HIG & Material 3）](#4-原生平台人机界面准则对齐apple-hig--material-3)

---

## 1. 现代 Web 与桌面容器栈（React / Vue / Tailwind / Electron / Tauri）

### 令牌注入与样式组织
- 用 `scripts/export_tokens.py --format css` 生成语义 CSS 变量（`--bg-canvas`、`--text-primary`、`--border-subtle` 等），在全局样式入口统一挂载，组件层一律消费语义变量而非散落原始十六进制色值或 Tailwind 默认色阶（如避免直接满屏硬写 `bg-indigo-600`）。
- 优先复用无样式/高可定制的可访问性组件原语（如 Radix UI / Headless UI / shadcn 体系），由其接管复杂的焦点陷阱（Focus Trap）、键盘方向键导航、`aria-*` 属性与弹层逃逸（`Esc`），我们专注打磨令牌质感与空间布局。
- 图标统一采用线框一致的矢量组件库（如 `lucide-react`、`@phosphor-icons/react` 或对应 Vue 包），全局统一尺寸梯度（紧凑 `14px/16px`、常规 `18px/20px`）与 `strokeWidth={1.5}`～`1.75`。

### Electron / Tauri 桌面壳专项要点
- **窗口拖拽区**：在自定义顶栏容器设置 `-webkit-app-region: drag`（Tauri 同时支持 `data-tauri-drag-region`），并在顶栏内**每一个** `<button>`、`<input>`、`<a>`、下拉触发器上显式设置 `-webkit-app-region: no-drag`。
- **桌面原生克制**：禁用浏览器默认的页面弹性橡皮筋滚动（`overscroll-behavior: none`）；为主工作区配置清晰的分割面板拖拽手柄（激活态高亮 `1px` 主点缀色细线）；遵循系统暗黑模式媒体查询 `prefers-color-scheme` 并支持应用内手动切换。

### 跨端响应式 CSS 防坑清单
- 全屏布局使用 `min-height: 100dvh`（可带 `100vh` 前置回退，但现代视口必须由 `dvh` 接管）；
- 悬停样式包裹在 `@media (hover: hover) and (pointer: fine)` 或现代框架的对应修饰条件中，避免触屏点击后悬停态卡死；
- 尊重用户系统减弱动态效果偏好：在 `@media (prefers-reduced-motion: reduce)` 下关闭位移动画，仅保留瞬时透明度切换。

---

## 2. 跨平台移动与客户端栈（Flutter / React Native）

运行 `scripts/export_tokens.py --format client` 可直接获取两套客户端的主题常量代码骨架。

### Flutter 工程落地规范
- **主题架构**：通过 `ThemeData` + 自定义 `ThemeExtension<AtelierColors>` 管理亮色与暗色两套语义色板，禁止在业务 Widget 树里硬编码 `Colors.black` 或 `Colors.deepPurple`。
- **中英混排与数字对齐**：在 `TextStyle` 中统一设置中文舒适行高 `height: 1.65`（桌面端 `1.5`），并在所有金额、计数器、表格数字样式上声明 `fontFeatures: const [FontFeature.tabularFigures()]`。
- **触控与安全区**：页面主体使用 `SafeArea`（底部长列表采用 `ListView(..., padding: EdgeInsets.only(bottom: MediaQuery.paddingOf(context).bottom + 16))` 让列表内容可滚过安全区而非被生硬截断）；紧凑小图标使用 `IconButton` 默认最小约束（`48×48` 逻辑像素）确保热区达标；列表与弹层交互遵循目标平台物理弹性（iOS `BouncingScrollPhysics` / Android `ClampingScrollPhysics`）。

### React Native / Expo 工程落地规范
- **样式与布局**：使用 `StyleSheet.create` 或主题 Hook 消费 `atelierTheme` 中的 `light / dark / geometry` 常量；外层使用 `react-native-safe-area-context` 的 `useSafeAreaInsets()` 精确注入顶底安全内边距，不盲目用过时的顶层容器切割底部背景。
- **触控体验**：交互按钮优先采用 `Pressable`，为小尺寸图标按钮配置 `hitSlop={10}` 补足 `44×44pt` 触控热区，并在 `style={({ pressed }) => ...}` 中提供轻微透明度或 `transform: [{ scale: 0.98 }]` 的按压触感反馈；数字文本添加 `fontVariant: ['tabular-nums']`。

---

## 3. 微信小程序与移动端轻量容器

- **尺寸单位与标尺换算**：以 `750rpx` 设计基准宽度对齐 `375pt` 逻辑视口（即 `1pt ≈ 2rpx`）。空间步进标尺严格按 `8rpx / 16rpx / 24rpx / 32rpx / 48rpx` 递增，杜绝 `26rpx`、`37rpx` 等非标随机值；最小独立可点热区不小于 **`88×88rpx`**。
- **自定义导航栏与胶囊避让**：启用自定义顶部导航时，必须通过 `wx.getMenuButtonBoundingClientRect()` 与窗口信息动态计算状态栏高度及右上角官方胶囊按钮的占空边界，严禁将搜索框或操作图标写死在右上角与微信原生胶囊重叠。
- **底部安全区与分包轻量图标**：底部固定结算栏/提交栏添加 `padding-bottom: calc(16rpx + env(safe-area-inset-bottom))`；图标优先使用内联洁净 SVG 背景或统一矢量字体图标，严禁用 Emoji 应付商业小程序功能入口。

---

## 4. 原生平台人机界面准则对齐（Apple HIG & Material 3）

当项目明确面向单一原生生态或追求极致平台原生融合感时，按以下核心特征校准：

| 设计维度 | Apple 生态（iOS / iPadOS / macOS HIG） | Android / Material 3 生态 |
| --- | --- | --- |
| **导航与层级结构** | iOS 偏好底部半透明背景模糊标签栏 + 大标题滚动收起导航栏 + 从右滑入层级与底部卡片抽屉；macOS 偏好左侧通高侧边栏（Source List）+ 顶部简洁工具栏。 | 移动端采用底部 Navigation Bar（3–5 项胶囊指示器）、Top App Bar 与明确主动作的右下角/底部扩展按钮（FAB，仅在确有单一高频创建动作时使用，不滥用）。 |
| **材质与表面区分** | 克制的分层半透明材质（Material Blur）仅用于悬浮导航栏、侧边栏或上下文菜单，主内容区保持纯净实底以确保长时阅读清晰度；分割线极细（`0.5pt–1pt`）。 | 依靠色调表面高度（Surface Container Lowest → Highest）的微妙底色阶差替代传统浓重投影来表达层级高低，配合温和圆角（`12dp–16dp`）。 |
| **反馈与无障碍** | 遵循系统动态字号缩放（Dynamic Type）、高对比度模式与轻触觉反馈（Haptics）节奏；破坏性动作（删除/清空）显式标红并置于操作表底部二次确认。 | 所有可点表面提供边界清晰的涟漪/按压状态层（State Layer，透明度 8%–12%），满足 `48×48dp` 触控目标与 `4.5:1` 文本对比度基线。 |
