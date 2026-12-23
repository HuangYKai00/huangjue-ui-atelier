# Data Model: Huangjue UI Atelier 全场景高定设计技能

**Feature**: `001-huangjue-ui-atelier`  
**Date**: 2026-12-23

## 1. `SkillManifest`（技能元数据与入口约束）

定义 `huangjue-ui-atelier/SKILL.md` 顶层元数据及结构边界。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `SkillManifest.name` | `string` | 必填；固定为 `"huangjue-ui-atelier"`，匹配 `^[a-z0-9]+(?:-[a-z0-9]+)*$`，长度 ≤ 64 且与目录名一致 | 技能唯一标识符 |
| `SkillManifest.description` | `string` | 必填；长度 ≤ 1024 字符；禁止包含 `<` 或 `>`；必须同时包含正向触发条件与反向不触发边界 | 供宿主路由匹配的触发描述 |
| `SkillManifest.version` | `string` | 必填；位于 `metadata.version`，遵循 `MAJOR.MINOR.PATCH` 语义化版本（初始 `"0.1.0"`） | 技能版本号 |
| `SkillManifest.body_lines` | `integer` | 必填；`SKILL.md` 总行数 ≤ 150，单章节连续行数 ≤ 70，标题深度 ≤ 3，列表嵌套深度 ≤ 3 | 弱模型高可读性与低上下文开销硬约束 |

---

## 2. `AestheticPreset`（内置审美预设实体）

定义 `references/presets.md` 与 `scripts/export_tokens.py` 共享的四大视觉基因预设。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `AestheticPreset.id` | `enum` | 必填；枚举值为 `"precision-tool"` \| `"fluid-consumer"` \| `"dense-cockpit"` \| `"editorial-narrative"` | 预设标准代号 |
| `AestheticPreset.palette_light` | `map<string, hex>` | 必填；包含 `bg_canvas`, `bg_surface`, `bg_elevated`, `text_primary`, `text_secondary`, `text_muted`, `border_subtle`, `border_strong`, `accent_primary`, `accent_foreground`, `success`, `warning`, `danger`；禁止纯黑 `#000000` 与蓝紫霓虹渐变 | 亮色主题语义色板 |
| `AestheticPreset.palette_dark` | `map<string, hex>` | 必填；键集合与 `palette_light` 完全一致；背景采用深中性色阶（如 `#09090B`～`#18181B`），严禁 `#000000` | 暗色主题语义色板 |
| `AestheticPreset.typography` | `object` | 必填；包含 `font_sans`, `font_mono`, `font_display`（工作台与工具类预设禁用衬线体）、`weights`（最多 3 档字重）、`cjk_body_line_height`（区间 `1.5`–`1.8`）、`tabular_nums`（布尔值，工作台强制 `true`） | 中英混排字体与字阶架构 |
| `AestheticPreset.geometry` | `object` | 必填；包含 `spacing_unit`（`4px` 基准）、`radius_sm`, `radius_md`, `radius_lg`（卡片圆角上限 ≤ `16px`，工作台 ≤ `10px`）、`border_width`（默认 `1px`） | 空间标尺与几何圆角参数 |
| `AestheticPreset.atmosphere` | `object` | 必填；包含 `density`（`1`–`10` 整数）、`variance`（`1`–`10` 整数）、`motion`（`1`–`10` 整数） | 审美气质三维参数 |

---

## 3. `DesignContract`（项目级 `DESIGN.md` 契约结构）

定义在目标业务项目中生成或更新的 `DESIGN.md` 文档区块模型。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `DesignContract.product_context` | `object` | 必填；包含产品定位、目标受众、主要载体（`desktop` \| `mobile` \| `hybrid` \| `web`）与基准预设 `preset_id` | 项目语境与端侧定位 |
| `DesignContract.tokens_summary` | `object` | 必填；记录当前生效的明/暗语义色值、字体栈、字重档位与 4px/8px 间距标尺，严禁遗留未替换方括号占位符 | 项目视觉令牌事实源 |
| `DesignContract.component_states` | `list<string>` | 必填；必须显式覆盖 `default`, `hover`, `active`, `focus`, `skeleton`, `empty`, `error` 七种状态规范 | 组件全交互状态契约 |
| `DesignContract.anti_slop_rules` | `list<string>` | 必填；至少包含 6 条明确禁止项（禁蓝紫霓虹渐变、禁 Emoji 图标、禁套娃三栏卡片、禁死黑背景、禁中文斜体、禁捏造假统计指标） | 项目级反套路违禁红线 |

---

## 4. `PlatformPhysicsProfile`（端侧物理交互规约）

定义 `references/desktop-and-mobile.md` 中的桌面端与移动端硬性交互边界。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `PlatformPhysicsProfile.target` | `enum` | 必填；枚举值为 `"desktop"` \| `"mobile"` \| `"responsive-web"` | 目标运行载体类别 |
| `PlatformPhysicsProfile.min_hit_target` | `string` | 必填；移动端不小于 `"44x44pt"`（Android `"48x48dp"` / 小程序 `"88x88rpx"`），桌面端紧凑控件不小于 `"28x28px"` | 最小可点击/触控尺寸 |
| `PlatformPhysicsProfile.safe_zones` | `list<string>` | 必填；桌面端包含窗口标题栏拖拽区与 `no-drag` 控件隔离；移动端包含顶部状态栏与底部 Home Indicator 安全区留白 | 物理安全边界约束 |
| `PlatformPhysicsProfile.input_constraints` | `list<string>` | 必填；桌面端要求可见键盘 `Focus` 环与快捷键支持；移动端强制核心功能“零 `Hover` 依赖”与单手拇指热区下沉 | 输入方式差异化约束 |

---

## 5. `SteeringDirective`（总监级语义调音指令）

定义 `references/steering-and-audit.md` 中的五种标准化迭代调音动作。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `SteeringDirective.action` | `enum` | 必填；枚举值为 `"quieter"` \| `"bolder"` \| `"polish"` \| `"compact"` \| `"touch-fit"` | 语义调音动作名称 |
| `SteeringDirective.adjustments` | `list<string>` | 必填；每项动作对应不少于 3 条可量化视觉调整参数（对比度、字阶比、内边距倍率、边框权重或热区尺寸） | 确定性视觉参数映射 |
| `SteeringDirective.invariants` | `list<string>` | 必填；强制声明调音前后不得删除既有业务字段、交互事件处理器与可访问性语义标签 | 业务逻辑无损保护边界 |

---

## 6. `AuditDiagnostic` & `AuditReport`（静态界面审计结果模型）

定义 `scripts/audit_ui_code.py` 输出的单条违规诊断与汇总报告结构。

| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `AuditDiagnostic.rule_id` | `enum` | 必填；枚举值为 `"anti-slop.emoji-icon"` \| `"anti-slop.neon-gradient"` \| `"anti-slop.fake-copy"` \| `"token.magic-spacing"` \| `"token.raw-pure-black"` \| `"platform.viewport-and-a11y"` | 扫描规则标识 |
| `AuditDiagnostic.severity` | `enum` | 必填；枚举值为 `"error"` \| `"warning"` | 严重级别 |
| `AuditDiagnostic.file` | `string` | 必填；使用正斜杠（POSIX 风格）相对路径，禁止输出无关本机隐私前缀 | 违规文件路径 |
| `AuditDiagnostic.line` | `integer` | 必填；正整数（≥ 1） | 违规所在行号 |
| `AuditDiagnostic.message` | `string` | 必填；非空中文诊断说明及具体修复建议 | 诊断详情与修复方向 |
| `AuditReport.passed` | `boolean` | 必填；默认模式下 `errors == 0` 为 `true`；`--strict` 模式下 `errors == 0 and warnings == 0` 为 `true` | 审计总判定结果 |
| `AuditReport.summary` | `object` | 必填；包含 `scanned_files`（≥ 0）、`errors`（≥ 0）、`warnings`（≥ 0）与按 `rule_id` 聚合的 `by_rule` 计数 | 统计摘要 |

### 状态流转（工作流生命周期）

```text
[未初始化项目]
   │  (Mode 1: init / system + export_tokens.py)
   ▼
[契约已锁定: DESIGN.md + Tokens]
   │  (Mode 2: build 两阶段构思与分块实现 / Mode 4: reconstruct 参考图借鉴或还原)
   ▼
[初版界面代码就绪]
   │  (Mode 5: audit ── audit_ui_code.py 静态扫描 + 双视口渲染走查)
   ├── 发现违规或视觉失衡 ──► (Mode 3: refine / steer 总监调音或定向修复) ──┐
   │                                                                        │
   ◄────────────────────────────────────────────────────────────────────────┘
   │  (零 Error 且通过双视口/降级核验单)
   ▼
[可交付商业级 UI]
```
