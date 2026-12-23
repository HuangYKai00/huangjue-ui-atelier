# Huangjue UI Atelier Constitution

## Core Principles

### I. 契约先行与反套路红线（Contract-First & Anti-Slop, NON-NEGOTIABLE）
任何 UI 生成、重构或视觉调优流程 MUST 先确立或读取项目设计契约（`DESIGN.md` 与结构化设计 Token），并在输出界面代码前执行“方案草拟 + 反模板自审”两阶段机制（Two-Pass）。严禁产出大模型默认统计均值套路（包括高饱和蓝紫霓虹渐变、以 Emoji 充当功能图标、无意义全大写英文眉标、三等分圆角卡片套娃、编造虚假统计指标与空洞营销口号）。

### II. 跨宿主通用与零外部重依赖（Host-Neutral & Zero-Dependency Core）
Skill 的指令文本、目录结构与可执行脚本 MUST 保持多 Agent 宿主中立（无缝兼容 Antigravity、Orca、Claude Code、Codex、Cursor 等通用技能加载器）。核心检查与 Token 导出脚本 MUST 仅依赖 Python 3 标准库（Python 3.10+），严禁强绑定收费生图 API、外部私有凭据或特定宿主的硬编码路径；当运行环境缺少浏览器渲染截图能力时，流程 MUST 优雅降级为结构化静态审计与人工走查清单，不得中断阻塞。

### III. 端侧物理规约与中英混排优先（Platform Physics & CJK-Latin Typography）
全场景设计 MUST 以目标载体的物理交互规律为第一约束，重点强化桌面端（窗口拖拽与标题栏、多栏分割视图、键盘快捷键与焦点环、高信息密度层级）与移动端（顶部状态栏与底部 `Safe Area` 安全区、`44pt/48dp` 最小触控热区、单手拇指操作带、零悬停依赖、手势与半屏抽屉）的差异化规约。所有界面 MUST 遵守中英混排排版标尺（合理中文行高、禁用中文斜体、数据与金额强制 `tabular-nums` 等宽对齐）并补齐完整交互状态闭环（`Default`、`Hover`、`Active`、`Focus`、`Skeleton`、`Empty`、`Error`）。

### IV. 渐进式披露与弱模型高可读性（Progressive Disclosure & Token Discipline）
信息架构 MUST 遵循职责单一与按需读取原则：`SKILL.md` 主入口严格控制在 150 行以内，仅承载工作模式选择、执行顺序、分支路由与停止条件；详细设计契约、四大审美预设字典、桌面/移动物理规约、技术栈映射与调音细则 MUST 拆分至 `references/` 按路径懒加载。每条指令只表达一个明确动作，同一规则全局只维护一处，兼顾低 Token 开销与弱模型执行的稳定性。

### V. 确定性程序兜底与视觉闭环验收（Deterministic Audit & Visual Verification）
凡具备明确客观判据的质量红线（如 UI 代码残留 Emoji 图标、非 4px/8px 标尺魔法间距、未走 Token 的硬编码杂色、移动端 `100vh` 视口跳动隐患、缺失无障碍标签与焦点态）MUST 交由 `scripts/` 下的确定性脚本机械扫描，不得仅靠提示词祈祷模型自觉。主观视觉质量（视觉锚点唯一性、留白呼吸感、对齐精度）MUST 通过桌面与移动双视口真实渲染截图或结构化总监走查表完成闭环验证后方可交付。

## 质量门禁与技术约束

- **技能规范合规**：Skill 目录、frontmatter 字段及资源引用 MUST 通过通用 Agent Skill 严格静态校验（等价于 `--public --strict --weak-model --universal` 标准，零错误、零隐私路径泄露）。
- **四大审美预设完备性**：内置预设库 MUST 完整覆盖 `precision-tool`（克制精密工具感）、`fluid-consumer`（现代灵动消费级 App）、`dense-cockpit`（高密度专业工作台）、`editorial-narrative`（杂志编辑与品牌叙事），每套预设均须提供明/暗双主题色板、字阶配对、圆角边框阴影策略与密度/动效参数。
- **多技术栈适配边界**：设计语义层与框架实现层解耦，按需支持现代 Web / 桌面容器（React、Vue、Tailwind、Electron、Tauri）、跨平台客户端与小程序（Flutter、React Native、微信小程序）及原生平台规范映射（Apple HIG、Material 3）。
- **安全与洁净度**：严禁在任何 Skill 文件、示例或脚本中混入本机个人目录路径、密钥令牌或单次对话的修改历史记录。

## 开发与演进工作流

- **规范驱动开发**：所有核心能力的新增与演进遵循 Spec Kit 流程（`constitution` → `specify` → `plan` → `tasks` → `implement`），先冻结需求规格与验收标准，再编写文档与脚本。
- **文档导航纪律**：超过 200 行的参考手册或字典文件 MUST 在一级标题下方提供标准 `## 目录` Markdown 锚点导航，确保 Agent 支持切片寻址阅读。
- **脚本可验证性**：所有内置 Python 工具脚本 MUST 支持 `--help` 与 `--json` 结构化输出，跨 Windows、macOS、Linux 路径兼容，并配备可独立运行的自检测试。

## Governance

本宪章为 `huangjue-ui-atelier` 项目的最高设计与工程准则，优先级高于任何临时提示词习惯。对核心原则、预设架构或跨宿主兼容承诺的修改必须先修订本宪章并说明影响范围；版本号遵循语义化版本规则（MAJOR：不兼容的原则移除或重定义；MINOR：新增核心原则或扩展模块约束；PATCH：措辞澄清与非语义微调）。每次规格评审与代码交付均须核对本宪章的五项核心原则。

**Version**: 1.0.0 | **Ratified**: 2026-12-23 | **Last Amended**: 2026-12-23
