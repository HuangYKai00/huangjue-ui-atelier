# Artifact Contract: 项目级 `DESIGN.md` 设计契约规范

**Feature**: `001-huangjue-ui-atelier`

当 Agent 在目标业务仓库执行 `init / system`（立规契约）模式时，产出的项目根目录 `DESIGN.md` 必须满足以下结构契约，确保人类开发者与任何 AI 编码 Agent 均能无歧义读取：

## 必需章节顺序与字段契约

1. **`# Design System Contract — <项目名称>`**
   - **`## 1. 产品定位与端侧基线（Product & Platform Baseline）`**
     - 明确说明：核心用户与高频任务、主要端侧载体（桌面客户端 / 移动端应用或小程序 / 双端协同 / 品牌网页）、选用的基准预设 ID（如 `precision-tool`）以及三维气质刻度（信息密度 Density、版式破格度 Variance、动效强度 Motion）。
   - **`## 2. 语义色彩令牌（Semantic Color Tokens）`**
     - 以表格同时列出亮色（Light）与暗色（Dark）精确色值及使用意图（Why）：背景三层（Canvas / Surface / Elevated）、文本三层（Primary / Secondary / Muted）、边框两层（Subtle / Strong）、唯一主点缀色（Accent Primary & Foreground）及语义状态色（Success / Warning / Danger）。
   - **`## 3. 中英混排与字阶架构（CJK-Latin Typography）`**
     - 明确西文与中文字体回退栈、等宽数据字体栈、允许的字重档位（不超过 3 档）、字阶表（字号 + 行高 + 字距）、禁用中文斜体与数字强制 `tabular-nums` 对齐规则。
   - **`## 4. 空间标尺、圆角与层次（Spatial Grid & Elevation）`**
     - 明确 4px/8px 步进标尺、端侧布局安全区与容器最大宽度、组件圆角梯度（小控件 / 卡片 / 模态层）以及“1px 微边框优先于浓重阴影”的层次策略。
   - **`## 5. 端侧物理与七态交互要求（Platform Physics & 7-State Matrix）`**
     - 按目标载体写明物理交互硬约束（桌面窗口/多栏/键盘焦点 或 移动安全区/`44pt` 触控热区/拇指带/零悬停依赖），并逐一定义 `Default`、`Hover`、`Active`、`Focus`、`Skeleton`、`Empty`、`Error` 七种状态的表现规则。
   - **`## 6. 反套路禁用红线（Anti-Slop Blacklist）`**
     - 明确列出本项目中严禁出现的视觉与文案反模式清单。

## 合规校验要求
- 文档中不得残留 `[PROJECT_NAME]`、`[HEX]`、待办标记等未替换模板占位符。
- 当目标项目已存在 `DESIGN.md` 时，更新操作必须保留用户已明确锁定的品牌色与既有业务组件约定，仅做增量补齐或经用户确认的修订。
