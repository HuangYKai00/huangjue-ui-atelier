# Phase 0 Research: Huangjue UI Atelier 全场景高定设计技能

**Feature**: `001-huangjue-ui-atelier`  
**Date**: 2026-12-23

## 1. 跨宿主 Agent Skill 目录与结构约束调研

- **Decision**: 将技能包放置于仓库根目录下的独立同名子目录 `huangjue-ui-atelier/`，仓库级自动化回归测试放置于仓库根目录 `tests/`。
- **Rationale**:
  1. 通用技能校验器要求技能目录名必须与 `SKILL.md` frontmatter 中的 `name`（`huangjue-ui-atelier`）严格一致，否则触发目录名不一致告警。
  2. 将开发期回归测试与反例样本置于仓库根 `tests/`，既能让用户通过 `npx skills add` 或直接拷贝 `huangjue-ui-atelier/` 获得最干净轻量的分发包（避免故意构造的违规 UI 反例样本污染技能包自身的体积与检索上下文），又能保证每次构建与提交都有完整的确定性回归测试覆盖。
- **Alternatives considered**:
  - *直接将仓库根目录作为技能根目录*：仓库根目录名称为中文 `设计` 且包含 `.specify/`、`specs/` 等研发管理产物，不符合 `kebab-case` 目录命名校验，也不利于干净分发。
  - *将反例样本放入 `huangjue-ui-atelier/tests/`*：技能包分发时无需携带大量违规前端代码夹具，置于仓库级 `tests/` 更清晰。

## 2. 弱模型高可读性与跨宿主通用性（Universal & Weak-Model Gates）

- **Decision**: `SKILL.md` 总行数控制在 110～145 行之间，标题层级不超过三级（`###`），单节不超过 60 行，单段不超过 350 字；所有正式文档使用宿主中立术语（“Agent”“宿主”“浏览器预览工具”），且避免出现易触发占位符误报的大写英文标记词。
- **Rationale**:
  1. 面向弱模型的严格静态门槛要求：`SKILL.md` 正文 ≤ 300 行（项目宪章进一步收紧为总行数 ≤ 150 行）、单节连续行数 ≤ 70 行、单段/列表项有效字符 ≤ 450、标题深度 ≤ 3、列表嵌套 ≤ 3。
  2. 所有 `references/*.md` 必须从 `SKILL.md` 通过相对 Markdown 链接直接可达；超过 200 行的综合字典文件统一在一级标题下配置 `## 目录` 锚点列表。
  3. 同一规则只在单一权威文件中完整表述，其他文件仅做简短跳转引用，彻底消除跨文档近似重复块与多源规则漂移。
- **Alternatives considered**:
  - *将色彩、字体、间距拆成十几个碎片小文件*：会导致单次新建界面需要连续发起 6～8 次文件读取调用，打碎视觉整体感并推高往返延迟；按“任务阶段 + 端侧物理 + 技术栈适配”拆分为 5 个高内聚参考文件是最佳平衡点。

## 3. 四大审美预设与多端设计令牌（Design Tokens）建模策略

- **Decision**: 采用语义化角色令牌（Semantic Role Tokens）作为单一数据源（内置在 `scripts/export_tokens.py` 与 `references/presets.md` 对齐），支持一键导出 4 种工程格式：`css`（CSS Custom Properties + 明暗主题）、`tailwind`（Tailwind v3/v4 兼容主题扩展片段）、`json`（W3C DTCG 风格结构化 JSON）、`client`（Flutter `ThemeExtension`/常量与 React Native `StyleSheet` 双端主题对象）。
- **Rationale**:
  1. 全场景覆盖桌面 Web/Electron/Tauri、移动端 H5/小程序、Flutter 与 React Native 的关键，不在于耦合具体组件库源码，而在于统一语义令牌角色：`bg-canvas`、`bg-surface`、`bg-elevated`、`text-primary`、`text-secondary`、`text-muted`、`border-subtle`、`border-strong`、`accent-primary`、`accent-foreground`、`semantic-success/warning/danger` 以及字阶、圆角、阴影和动效曲线。
  2. 颜色体系强制排除高饱和蓝紫霓虹渐变与纯黑 `#000000`，确保暗色模式层次通透、亮色模式干净克制。
- **Alternatives considered**:
  - *仅输出 CSS 变量*：无法直接服务 Flutter、React Native 与原生客户端项目，违背“偏向桌面与移动端”的全场景定位。

## 4. 确定性“去 AI 味”静态审计器（`audit_ui_code.py`）检测规则设计

- **Decision**: 使用 Python 3.10+ 标准库（`argparse`、`ast`/`re`、`json`、`pathlib`）实现多后缀界面源码扫描器（支持 `.html`、`.css`、`.scss`、`.jsx`、`.tsx`、`.vue`、`.svelte`、`.dart`、`.wxml`、`.wxss`），聚焦 6 类高置信度、低误报的客观检测规则：
  1. `anti-slop.emoji-icon`：检测按钮、导航、标题、徽标或图标属性中的 Emoji 字符（排除注释与测试断言说明）。
  2. `anti-slop.neon-gradient`：检测典型的蓝紫/粉紫高饱和渐变组合（如 Tailwind `from-indigo-*` / `via-purple-*` / `to-pink-*` 或高饱和蓝紫线性渐变 CSS）与霓虹外发光阴影。
  3. `anti-slop.fake-copy`：检测常见虚假占位词与套路统计（如 `Acme Corp`、`Lorem ipsum`、`99.99% SLA`、`Unlock your potential`、`赋能未来` 等可疑模板文案）。
  4. `token.magic-spacing`：检测脱离 4px/8px 空间标尺的任意像素魔法值（如 `p-[13px]`、`mt-[19px]`、`margin: 17px`；允许 `1px`/`2px` 微边框与微调值）。
  5. `token.raw-pure-black`：检测样式中直接硬编码死黑背景 `#000000` / `bg-black`（提示改用深中性色令牌）。
  6. `platform.viewport-and-a11y`：检测移动端不安全的 `100vh` / `h-screen`（建议 `100dvh` / `min-h-dvh` 或安全区适配），以及 `<img>` 缺失 `alt`、纯图标 `<button>` 缺失 `aria-label`/`title` 等基础可访问性缺陷。
- **Rationale**: 纯正则若不区分文件类型和注释容易产生误报；通过剥离代码块注释、区分样式上下文并划分 `error`（硬伤）与 `warning`（审美/平台风险）两级严重度，可以实现对典型反例 100% 检出且对合规代码误报率 < 5%。
- **Alternatives considered**:
  - *引入 Node.js ESLint / PostCSS AST 解析器*：需要用户环境安装 `node_modules`，破坏零外部依赖与跨平台即插即用原则。

## 5. 桌面端与移动端物理交互规约及中英混排标尺研究

- **Decision**: 将桌面端与移动端物理差异固化为可核查的参数矩阵，并与中英混排标尺绑定为新建/走查必检项：
  - **桌面端物理规约**：标题栏/窗口拖拽安全区（Electron/Tauri `-webkit-app-region: drag` 且交互控件显式 `no-drag`）、三栏/双栏可伸缩面板宽度区间（侧栏 `220px–280px`）、紧凑正文字号（`13px–14px`）、完整键盘导航（`Tab`、`Esc`、快捷键提示徽标）与细腻指针悬停态。
  - **移动端物理规约**：顶部状态栏与底部 Home Indicator 安全区（`env(safe-area-inset-*)` / `SafeArea`）、最小触控目标（iOS `44×44pt` / Android `48×48dp` / 小程序 `88×88rpx`）、高频主操作下沉至屏幕下半部拇指热区、核心动作零 `Hover` 依赖、优先采用底部半屏抽屉（Bottom Sheet）替代居中密集大弹窗。
  - **中英混排标尺**：中文正文行高 `1.65–1.75`（桌面高密度面板 `1.5–1.6`）、标题行高 `1.25–1.35`；全局字重不超过 3 档（`400` / `500` / `600` 或 `700`）；严禁中文斜体（`font-style: italic` 仅限特定西文引用）；一切数据表格、金额、计时器、徽标计数强制开启 `font-variant-numeric: tabular-nums`（客户端开启 `FontFeature.tabularFigures()`）。
- **Rationale**: 直接击穿英文通用设计技能在中文软件界面和双端原生体验上的盲区。
- **Alternatives considered**:
  - *仅提供响应式断点说明*：响应式断点（如 `<768px` 单列折叠）只能解决网页缩放，解决不了桌面客户端窗口交互与移动端触控热区、安全区、手势抽屉的本质差异。
