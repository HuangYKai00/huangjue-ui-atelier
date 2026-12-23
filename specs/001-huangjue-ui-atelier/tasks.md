---

description: "Task list for Huangjue UI Atelier full-scenario design skill implementation"
---

# Tasks: Huangjue UI Atelier 全场景高定设计技能

**Input**: Design documents from `/specs/001-huangjue-ui-atelier/`

**Prerequisites**: `plan.md` (required), `spec.md` (required for user stories), `research.md`, `data-model.md`, `contracts/`

**Tests**: 根据项目宪章“脚本可验证性”门禁与 `plan.md` 规划，内置 CLI 工具脚本配套标准库 `unittest` 自动化测试与正反例 UI 样本夹具。

**Organization**: 任务按用户故事（US1～US4）分组编排，确保每个用户故事均可独立实现、独立验收并渐进交付价值。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可并行执行（操作不同文件且无未完成前置依赖）
- **[Story]**: 所属用户故事标签（`[US1]`、`[US2]`、`[US3]`、`[US4]`）
- 每项任务均包含明确目标文件路径及对 `data-model.md` / `contracts/` 的精确引用

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 初始化仓库 `.gitignore`、技能包标准目录骨架与自动化测试目录结构

- [ ] T001 配置仓库级 `.gitignore`（忽略 `__pycache__/`、`*.pyc`、临时测试输出）于 `.gitignore`
- [ ] T002 按 `plan.md` 创建技能包与测试目录骨架（`huangjue-ui-atelier/references/`、`huangjue-ui-atelier/scripts/`、`tests/fixtures/`）并在 `tests/__init__.py` 建立测试包入口

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 完成所有用户故事共享的主入口骨架与核心设计契约规范（阻塞后续故事分流）

**⚠️ CRITICAL**: 完成本阶段后，Agent 才能通过统一主入口路由至各用户故事对应的参考手册与脚本

- [ ] T003 编写主技能入口文件 `huangjue-ui-atelier/SKILL.md`，严格遵循 `data-model.md` 中 `SkillManifest.name`、`SkillManifest.description`、`SkillManifest.version` 与 `SkillManifest.body_lines` 的定义，确立五大工作模式路由、阶段停止条件及 `references/` 与 `scripts/` 的按需读取链接
- [ ] T004 [P] 编写设计契约与中英混排基础规范 `huangjue-ui-atelier/references/design-contract.md`，完整实现 `contracts/design-md-contract.md` 六大章节契约，并覆盖 `data-model.md` 中 `DesignContract.product_context`、`DesignContract.tokens_summary`、`DesignContract.component_states` 与 `DesignContract.anti_slop_rules` 的约束定义

**Checkpoint**: 技能主入口与核心设计契约基线就绪，各用户故事可按优先级推进或并行开发

---

## Phase 3: User Story 1 - 建立项目设计契约与四大审美预设选型 (Priority: P1) 🎯 MVP

**Goal**: 提供完整的四大全场景审美预设字典与多平台设计令牌一键导出工具，支持任何新老项目快速生成 `DESIGN.md` 与跨端主题令牌

**Independent Test**: 运行 `python huangjue-ui-atelier/scripts/export_tokens.py --list` 及四种 `--format` 导出命令均以退出码 `0` 产出无占位符令牌，并通过 `python -m unittest tests/test_export_tokens.py` 全部断言

### Tests for User Story 1

- [ ] T005 [P] [US1] 按 `contracts/cli-contracts.md` 编写令牌导出工具单元测试（覆盖 `--list`、`--json` 结构化输出、四套预设、四种导出格式、自定义 `--accent` 覆盖及非法 `#000000` 退出码 `2` 校验）于 `tests/test_export_tokens.py`

### Implementation for User Story 1

- [ ] T006 [P] [US1] 编写四大审美预设参考字典 `huangjue-ui-atelier/references/presets.md`（若超过 200 行须在顶部提供 `## 目录` 锚点导航），严格依据 `data-model.md` 中 `AestheticPreset.id`、`AestheticPreset.palette_light`、`AestheticPreset.palette_dark`、`AestheticPreset.typography`、`AestheticPreset.geometry` 与 `AestheticPreset.atmosphere` 定义四套预设的明暗色板、字阶、几何与气质参数
- [ ] T007 [US1] 实现零第三方依赖的多平台设计令牌导出脚本 `huangjue-ui-atelier/scripts/export_tokens.py`，对齐 `contracts/cli-contracts.md` 签名（含 `--list` 与 `--json` 结构化输出）并与 `data-model.md` 中 `AestheticPreset.id`、`AestheticPreset.palette_light`、`AestheticPreset.palette_dark`、`AestheticPreset.typography`、`AestheticPreset.geometry`、`AestheticPreset.atmosphere` 保持单一语义映射（支持 `css`、`tailwind`、`json`、`client` 输出）

**Checkpoint**: User Story 1 独立可用——可查询四大预设并为 Web、桌面与移动客户端一键导出设计令牌及生成 `DESIGN.md`

---

## Phase 4: User Story 2 - 桌面与移动端优先的新界面两阶段构建 (Priority: P1)

**Goal**: 为新建界面流程注入桌面端/移动端物理交互规约与多技术栈工程落地映射，确保两阶段构建产出兼具端侧原生手感与 7 态交互闭环的产品界面

**Independent Test**: 审阅 `huangjue-ui-atelier/SKILL.md` 的 `build` 模式链路与新增两份参考文档，确认从主入口一键可达且完整覆盖桌面窗口/多栏/焦点、移动安全区/`44pt` 热区/拇指带/零悬停依赖及三大技术栈载体映射

### Implementation for User Story 2

- [ ] T008 [P] [US2] 编写桌面端与移动端物理交互规约手册 `huangjue-ui-atelier/references/desktop-and-mobile.md`，完整落实 `data-model.md` 中 `PlatformPhysicsProfile.target`、`PlatformPhysicsProfile.min_hit_target`、`PlatformPhysicsProfile.safe_zones` 与 `PlatformPhysicsProfile.input_constraints` 的双端硬约束及两阶段构思自审表
- [ ] T009 [P] [US2] 编写跨技术栈与原生设计规范适配手册 `huangjue-ui-atelier/references/stack-adapters.md`，建立语义令牌与端侧规约在现代 Web/桌面容器（React/Vue/Tailwind/Electron/Tauri）、跨平台客户端与小程序（Flutter/React Native/微信小程序）及原生平台准则（Apple HIG / Material 3）中的落地映射

**Checkpoint**: User Story 1 与 User Story 2 均独立闭环——具备从立规选型到桌面/移动新界面两阶段构建的完整指导能力

---

## Phase 5: User Story 3 - 确定性“去 AI 味”扫描与双视口视觉闭环验收 (Priority: P2)

**Goal**: 交付零依赖 Python 静态界面代码审计脚本与双视口真实渲染验收规程，以机械规则兜底消除五大高频“AI 味”硬伤与跨端无障碍隐患

**Independent Test**: 对 `tests/fixtures/bad_ai_slop_sample.tsx` 运行 `audit_ui_code.py` 检出全部 6 类违规且退出码为 `1`；对 `tests/fixtures/clean_atelier_sample.tsx` 运行 `--strict` 退出码为 `0`（零误报）；`python -m unittest tests/test_audit_ui_code.py` 全部通过

### Tests & Fixtures for User Story 3

- [ ] T010 [P] [US3] 创建包含 6 类典型违规特征（Emoji 图标、蓝紫霓虹渐变、虚假模板文案、非标尺魔法间距、硬编码纯黑背景、`100vh` 与缺失无障碍属性）的反例样本 `tests/fixtures/bad_ai_slop_sample.tsx` 及严格合规的正例样本 `tests/fixtures/clean_atelier_sample.tsx`
- [ ] T011 [P] [US3] 按 `contracts/cli-contracts.md` 编写静态审计器单元测试（覆盖 6 类规则检出率 100%、正例严格模式零误报、`--json` 输出契约及路径不存在退出码 `2`）于 `tests/test_audit_ui_code.py`

### Implementation for User Story 3

- [ ] T012 [US3] 实现零第三方依赖的静态界面代码审计脚本 `huangjue-ui-atelier/scripts/audit_ui_code.py`，遵循 `contracts/cli-contracts.md` 参数与退出码契约，并严格按 `data-model.md` 中 `AuditDiagnostic.rule_id`、`AuditDiagnostic.severity`、`AuditDiagnostic.file`、`AuditDiagnostic.line`、`AuditDiagnostic.message`、`AuditReport.passed` 与 `AuditReport.summary` 输出诊断结果
- [ ] T013 [US3] 在 `huangjue-ui-atelier/references/steering-and-audit.md` 中建立桌面 `1440px` 与移动 `375px` 双视口真实渲染视觉走查清单及无浏览器环境优雅降级核验规程（服务 US3 视觉验收闭环）

**Checkpoint**: User Story 3 独立可用——既能通过 `audit_ui_code.py` 完成确定性静态质量扫描，也具备完整的双视口与无预览降级验收规程

---

## Phase 6: User Story 4 - 总监级语义调音与参考画面借鉴/还原 (Priority: P3)

**Goal**: 提供五大语义化总监调音动作（Quieter / Bolder / Polish / Compact / Touch-fit）以及参考图“借风格 vs 1:1 还原”拆解策略

**Independent Test**: 核查 `huangjue-ui-atelier/references/steering-and-audit.md` 与 `huangjue-ui-atelier/SKILL.md` 对应模式链接，确认五种调音动作的参数映射、业务不变量保护及参考图分流解构步骤均完整可执行

### Implementation for User Story 4

- [ ] T014 [US4] 在 `huangjue-ui-atelier/references/steering-and-audit.md` 中补充五大总监调音动作与参考图解构章节，完整实现 `data-model.md` 中 `SteeringDirective.action`、`SteeringDirective.adjustments` 与 `SteeringDirective.invariants` 的参数映射及“借风格重组 vs 1:1 还原”执行准则

**Checkpoint**: 全部 4 个用户故事及五大工作模式均已完整实现并可独立验证

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: 补齐面向公开发布的使用说明文档，执行跨文档去重、隐私扫描与端到端严格验收

- [ ] T015 [P] 编写面向人类使用者的公开发布级说明文档 `huangjue-ui-atelier/README.md`（涵盖核心价值、Agent 与 `npx skills add` 双安装入口、无需额外密钥配置说明、五大模式与脚本用法、Windows/macOS/Linux 兼容范围及适用边界与数据隐私章节）
- [ ] T016 对齐审查 `huangjue-ui-atelier/SKILL.md` 与 `huangjue-ui-atelier/references/*.md` 的双向链接、章节行数与目录锚点，确保无跨文件重复段落、无宿主品牌硬编码耦合且 `SKILL.md` 总行数 ≤ 150 行
- [ ] T017 按 `specs/001-huangjue-ui-atelier/quickstart.md` 依次执行 `python -m unittest discover -s tests -v`、CLI 冒烟验证与 `validate_skill.py .\huangjue-ui-atelier --public --strict --weak-model --universal` 严格静态门禁校验，确保零错误零警告

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无前置依赖，立即执行（`T001`～`T002`）
- **Foundational (Phase 2)**: 依赖 Phase 1 完成，阻塞所有用户故事阶段（`T003`～`T004`）
- **User Stories (Phase 3～Phase 6)**: 均仅依赖 Phase 2 完成：
  - **US1 (P1)**、**US2 (P1)**、**US3 (P2)**、**US4 (P3)** 操作各自的独立参考文件与脚本文件，具备天然并行条件；单人顺序执行时按 `US1 → US2 → US3 → US4` 推进
- **Polish (Phase 7)**: 依赖全部用户故事（Phase 3～Phase 6）完成（`T015`～`T017`）

### User Story Dependencies

- **User Story 1 (P1)**: 依赖 Phase 2（`SKILL.md` + `design-contract.md`）；不依赖其他用户故事
- **User Story 2 (P1)**: 依赖 Phase 2；与 US1 无文件写冲突，可独立测试
- **User Story 3 (P2)**: 依赖 Phase 2；静态审计脚本与夹具完全独立，可独立运行测试
- **User Story 4 (P3)**: 依赖 Phase 2；在走查环节可联动调用 US3 的 `audit_ui_code.py`，但文档规程可独立编写与审阅

### Within Each User Story

- 包含测试脚本的故事（US1、US3）先编写测试/夹具任务（`T005`、`T010`、`T011`），再实现对应脚本（`T007`、`T012`）并验证测试由红转绿
- 参考文档与独立脚本标记 `[P]` 的任务可并行落盘

### Parallel Opportunities

- Phase 2 中 `T004` 可与 `T003` 并行起草（最终在 `T016` 复核链接）
- Phase 3 中 `T005`（单测）与 `T006`（`presets.md`）可并行
- Phase 4 中 `T008`（`desktop-and-mobile.md`）与 `T009`（`stack-adapters.md`）完全并行
- Phase 5 中 `T010`（正反例样本夹具）与 `T011`（审计单测）可并行
- Phase 2 完成后，US1、US2、US3、US4 四个故事因文件完全正交，可由多个子 Agent 并行推进

---

## Parallel Example: User Story 1 & User Story 2

```bash
# Phase 3 (US1) 并行任务：
Task T005: "编写令牌导出工具单元测试 tests/test_export_tokens.py"
Task T006: "编写四大审美预设参考字典 huangjue-ui-atelier/references/presets.md"

# Phase 4 (US2) 并行任务：
Task T008: "编写桌面端与移动端物理交互规约手册 huangjue-ui-atelier/references/desktop-and-mobile.md"
Task T009: "编写跨技术栈与原生设计规范适配手册 huangjue-ui-atelier/references/stack-adapters.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 + User Story 2 Core P1)

1. 完成 Phase 1（Setup）与 Phase 2（Foundational：`SKILL.md` + `design-contract.md`）
2. 完成 Phase 3（US1：四大审美预设 + `export_tokens.py` 多平台令牌导出）并跑通单测 → **最小可用立规 MVP 就绪**
3. 完成 Phase 4（US2：桌面/移动物理交互规约 + 多技术栈适配）→ **完整 P1 新建界面能力就绪**

### Incremental Delivery

1. `Setup + Foundational` → 技能骨架与设计契约标准就位
2. `+ US1 (P1)` → 支持一键生成项目 `DESIGN.md` 与四大预设跨端 Token
3. `+ US2 (P1)` → 支持桌面软件与移动应用/小程序高水准两阶段界面构建
4. `+ US3 (P2)` → 补齐 `audit_ui_code.py` 机械去 AI 味扫描器与测试闭环
5. `+ US4 (P3)` → 补齐总监级五大调音指令与参考图借鉴/还原能力
6. `+ Polish` → 补齐公开级 `README.md` 并通过四重严格静态校验门禁
