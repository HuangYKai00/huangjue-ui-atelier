# 四大审美预设完整参数字典

> 上级入口：[SKILL.md](../SKILL.md)（在 `init` 立规契约模式与新建选型时读取本文件；对应代码自动导出工具为 `scripts/export_tokens.py`）

## 目录

- [1. 预设选型总览与气质刻度对照](#1-预设选型总览与气质刻度对照)
- [2. 预设一：precision-tool（克制精密工具感）](#2-预设一precision-tool克制精密工具感)
- [3. 预设二：fluid-consumer（现代灵动消费级应用）](#3-预设二fluid-consumer现代灵动消费级应用)
- [4. 预设三：dense-cockpit（高密度专业工作台）](#4-预设三dense-cockpit高密度专业工作台)
- [5. 预设四：editorial-narrative（杂志编辑与品牌叙事）](#5-预设四editorial-narrative杂志编辑与品牌叙事)
- [6. 品牌主色融合与校准规则](#6-品牌主色融合与校准规则)

---

## 1. 预设选型总览与气质刻度对照

每套预设均通过三个维度锁定画面性格：**信息密度（Density 1–10）**、**版式破格度（Variance 1–10）**、**动效强度（Motion 1–10）**。切忌在同一产品主流程中混搭两套中性灰阶冷暖不同的预设。

| 预设 ID | 中文定位 | Density | Variance | Motion | 首选端侧与典型业务载体 |
| --- | --- | :---: | :---: | :---: | --- |
| **`precision-tool`** | 克制精密工具感 | `6` | `3` | `4` | 桌面端生产力客户端、知识库与笔记软件、开发者工具、AI 协作工作区 |
| **`fluid-consumer`** | 现代灵动消费级应用 | `4` | `5` | `6` | 移动端原生体验应用、微信小程序、生活消费服务、个人健康与社群产品 |
| **`dense-cockpit`** | 高密度专业工作台 | `9` | `2` | `2` | 多面板桌面专业软件、数据监控与金融终端、企业级 ERP/CRM 核心操作台 |
| **`editorial-narrative`** | 杂志编辑与品牌叙事 | `3` | `8` | `5` | 产品发布官网、品牌故事落地页、深度长文阅读器、设计作品集展示 |

---

## 2. 预设一：`precision-tool`（克制精密工具感）

**设计哲学**：对标 Raycast / Linear / Arc 等现代标杆桌面客户端。摒弃苍白平淡的纯白底线框感，采用“微冷调外框画布 + 内嵌高光工作岛（Framed Island）”的空间层次，搭配经光学降噪校准的电光鸢尾蓝（Electric Iris，`#5E6AD2` / `#6E7BF2`）焦点色、顶部 `1px` 镜面内高光与阻尼微动效；桌面工作台场景默认推荐启用**深邃曜石暗色（Dark-First）**并支持一键切换明暗主题。

### 明暗语义色板
| 语义令牌 | Light 色值 | Dark 色值 | 角色与使用边界 |
| --- | :---: | :---: | --- |
| `bg_canvas` | `#F2F4F8` | `#08090C` | 外框窗口底（配合顶光柔晕衬托内嵌圆角主工作岛） |
| `bg_surface` | `#FFFFFF` | `#101217` | 内嵌主工作岛面板、核心卡片表面 |
| `bg_elevated` | `#EAECEF` | `#171A21` | 悬浮命令面板（`⌘K`）、分段胶囊底槽、快捷键键帽底 |
| `text_primary` | `#12141A` | `#F4F5F8` | 核心正文、大号焦点指标数字与主标题 |
| `text_secondary` | `#4F5565` | `#9499A6` | 次级描述、侧边栏常规导航项、属性标签 |
| `text_muted` | `#7E8596` | `#636978` | 占位提示、快捷键提示字符、时间戳 |
| `border_subtle` | `#E3E6EE` | `#20242E` | 常规分割细线（暗色模式优先配合顶边镜面内高光使用） |
| `border_strong` | `#CDD2DF` | `#323846` | 立体键帽底座、输入框悬停描边、高亮分组边界 |
| `accent_primary` | `#5E6AD2` | `#6E7BF2` | 校准电光鸢尾色（主行动斜面按钮、激活滑块指示器、SVG 折线主色） |
| `accent_foreground` | `#FFFFFF` | `#FFFFFF` | 主点缀色底上的文字与图标色 |
| `success / warning / danger` | `#15803D` / `#B45309` / `#BE123C` | `#34D399` / `#FBBF24` / `#FB7185` | 呼吸状态圆点、微染色胶囊（`12%` 透明底）与遥测分段条 |

### 排版、几何与标志性特征
- **字体栈**：无衬线 `'Geist', 'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', 'Microsoft YaHei UI', sans-serif`；等宽 `'Geist Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace`；**禁用衬线体**。
- **字重与行高**：字重仅用 `400 / 500 / 600`；中文正文行高 `1.6`；全局数字开启 `tabular-nums`。
- **几何与阴影**：基准步进 `4px`；圆角 `sm: 6px`、`md: 8px`、`lg: 12px`；面板分隔依靠 `1px` 实线边框，仅模态弹窗与悬浮下拉菜单允许极轻贴合阴影（`0 8px 24px rgba(0,0,0,0.08)`）。

---

## 3. 预设二：`fluid-consumer`（现代灵动消费级应用）

**设计哲学**：面向移动触控与大众日常高频使用，强调亲和呼吸感、柔和层次与顺滑的物理手势反馈。采用清透的青碧色（Jade Teal）作为点缀色，彻底跳出千篇一律的科技紫。

### 明暗语义色板
| 语义令牌 | Light 色值 | Dark 色值 | 角色与使用边界 |
| --- | :---: | :---: | --- |
| `bg_canvas` | `#F7F8FA` | `#0E1116` | 页面背景底（衬托纯白分组卡片） |
| `bg_surface` | `#FFFFFF` | `#161B22` | 内容分组模块、底部导航栏 |
| `bg_elevated` | `#FFFFFF` | `#1F2630` | 底部半屏抽屉（Bottom Sheet）、操作弹窗 |
| `text_primary` | `#111827` | `#F3F4F6` | 主标题、列表核心标题、金额主数字 |
| `text_secondary` | `#4B5563` | `#9CA3AF` | 摘要说明、副标签 |
| `text_muted` | `#9CA3AF` | `#6B7280` | 辅助注脚、已读弱化信息 |
| `border_subtle` | `#EEF0F4` | `#242C37` | 列表内部分割线（左侧对齐正文起点） |
| `border_strong` | `#D1D5DB` | `#374151` | 搜索框、次要线性按钮描边 |
| `accent_primary` | `#0D9488` | `#14B8A6` | 核心主行动按钮、激活页签与开关选中态 |
| `accent_foreground` | `#FFFFFF` | `#042F2E` | 点缀底上的高可读对比前景色 |
| `success / warning / danger` | `#16A34A` / `#D97706` / `#DC2626` | `#22C55E` / `#F59E0B` / `#F87171` | 订单/任务/表单反馈色 |

### 排版、几何与标志性特征
- **字体栈**：`'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', 'Microsoft YaHei UI', sans-serif`；等宽 `'JetBrains Mono', ui-monospace, SFMono-Regular, monospace`。
- **字重与行高**：字重 `400 / 500 / 600`；中文正文行高 `1.7`，阅读松弛舒适；价格与计数开启 `tabular-nums`。
- **几何与动效**：基准步进 `4px`；触控友好圆角 `sm: 8px`、`md: 12px`、`lg: 16px`（严禁超过 `20px` 变成臃肿玩具感）；抽屉展开与列表切换使用阻尼弹簧过渡（`stiffness: 260, damping: 26`），只动画化 `transform` 与 `opacity`。

---

## 4. 预设三：`dense-cockpit`（高密度专业工作台）

**设计哲学**：为每天连续操作数小时的专业用户设计。把每一寸屏幕空间留给高价值信息与高频操作，消除松散留白与大圆角卡片，以网格分割线、紧凑字阶和绝对对齐的数据列构建“驾驶舱秩序”。

### 明暗语义色板
| 语义令牌 | Light 色值 | Dark 色值 | 角色与使用边界 |
| --- | :---: | :---: | --- |
| `bg_canvas` | `#F1F3F5` | `#0B0D11` | 顶栏、工具坞与工作区底框 |
| `bg_surface` | `#F8F9FA` | `#12151C` | 属性检查器、树形导航侧栏 |
| `bg_elevated` | `#FFFFFF` | `#1A1E28` | 核心画布/数据表格主区、浮动上下文菜单 |
| `text_primary` | `#0F172A` | `#E2E8F0` | 表格关键字段、面板主标题 |
| `text_secondary` | `#334155` | `#94A3B8` | 表头列名、筛选器标签、工具栏文字 |
| `text_muted` | `#64748B` | `#64748B` | 行号、坐标参数、禁用项 |
| `border_subtle` | `#E2E8F0` | `#1E2430` | 多栏面板通高分割线、表格行细线 |
| `border_strong` | `#CBD5E1` | `#2E3748` | 焦点输入框、固定列冻结边界 |
| `accent_primary` | `#0284C7` | `#38BDF8` | 当前激活工具、选中表格行高亮边、主执行动作 |
| `accent_foreground` | `#FFFFFF` | `#082F49` | 激活控件上的前景色 |
| `success / warning / danger` | `#15803D` / `#B45309` / `#BE123C` | `#4ADE80` / `#FBBF24` / `#FB7185` | 实时状态灯、监控告警与异常涨跌 |

### 排版、几何与标志性特征
- **字体栈**：`'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei UI', sans-serif`；等宽 `'JetBrains Mono', 'Geist Mono', Consolas, monospace`；**严禁任何衬线体**。
- **字重与行高**：字重 `400 / 500 / 600`；桌面基准正文字号收敛至 `13px`（辅助属性 `12px`），中文行高 `1.5`；**所有数值、ID、时间、百分比强制使用等宽字体或 `tabular-nums` 右对齐/小数点对齐**。
- **几何与反卡片策略**：圆角极克制 `sm: 4px`、`md: 6px`、`lg: 8px`；**禁止在多面板内部再堆砌带阴影的独立卡片**，一律改用 `1px` 顶边/侧边通栏分割线划分区域；动效收敛至瞬时状态反馈（`80ms–120ms`）。

---

## 5. 预设四：`editorial-narrative`（杂志编辑与品牌叙事）

**设计哲学**：打破传统互联网模板的均质网格，像独立纸质刊物与顶级设计工作室官网一样，用温暖纸感底色、强烈的标题正文字号反差、非对称留白和单一视觉锚点讲好产品故事。

### 明暗语义色板
| 语义令牌 | Light 色值 | Dark 色值 | 角色与使用边界 |
| --- | :---: | :---: | --- |
| `bg_canvas` | `#FAF8F5` | `#121110` | 暖调纸感主画布 / 深炭墨底 |
| `bg_surface` | `#F3EFEA` | `#1C1917` | 章节交替色块、引用与注解底块 |
| `bg_elevated` | `#FFFFFF` | `#262320` | 产品实机演示外框、交互卡片 |
| `text_primary` | `#1C1917` | `#F5F5F4` | 叙事大标题、深度正文 |
| `text_secondary` | `#57534E` | `#A8A29E` | 导语引言、图注说明 |
| `text_muted` | `#78716C` | `#78716C` | 章节序号、阅读时长与页脚版权 |
| `border_subtle` | `#E7E2DA` | `#292524` | 报刊风纤细横线（Hairline Rule） |
| `border_strong` | `#D6CFC4` | `#44403C` | 重点对比表格线、主表单描边 |
| `accent_primary` | `#C2410C` | `#EA580C` | 赤陶朱砂强调色（仅用于唯一核心转化按钮与关键锚点） |
| `accent_foreground` | `#FFFFFF` | `#FFFFFF` | 主转化按钮文字色 |
| `success / warning / danger` | `#15803D` / `#B45309` / `#B91C1C` | `#22C55E` / `#F59E0B` / `#EF4444` | 表单交互反馈语义色 |

### 排版、几何与标志性特征
- **字体栈**：展示大标题可选现代高对比衬线 `'Instrument Serif', 'Fraunces', 'Source Han Serif SC', 'Songti SC', serif`（也可全站统一高品质人文无衬线）；正文无衬线 `'Plus Jakarta Sans', -apple-system, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif`；等宽 `'JetBrains Mono', ui-monospace, monospace`。
- **字重与行高**：字重 `400 / 500 / 700`；中文长文行高 `1.78`；展示标题采用 `clamp()` 响应式流式缩放。
- **几何与构图**：圆角 `sm: 4px`、`md: 8px`、`lg: 12px`；**禁止首屏生硬居中三件套与底部三等分特性卡片**——改用左对齐非对称分栏（如 `5:7` 栅格）、交错图文叙事（Zig-Zag）或首屏直接嵌入可交互的产品真实切片。

---

## 6. 品牌主色融合与校准规则

当用户项目已有明确品牌色（需要覆盖预设默认 `accent_primary`）时：
1. **饱和度与明度克制**：避免直接使用刺眼的荧光纯色（如 `#00FF00`、`#FF00FF`）；在暗色模式下应将亮色版主色明度适度提亮 8%～15%，防止深底上发闷看不清。
2. **前景色可读性校验**：根据 `accent_primary` 的相对亮度自动匹配高对比 `accent_foreground`（确保正文按钮对比度 ≥ `4.5:1`，大号文字或图标对比度 ≥ `3:1`）。
3. **中性色冷暖顺应**：偏冷品牌色（蓝、青、翠绿）搭配 `precision-tool` 或 `dense-cockpit` 的冷/中性锌灰；偏暖品牌色（橙、琥珀、绯红）优先搭配 `editorial-narrative` 的暖石色中性灰，杜绝冷底配脏暖灰的违和感。
