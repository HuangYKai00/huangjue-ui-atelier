# Implementation Plan: Huangjue UI Atelier 全场景高定设计技能

**Branch**: `001-huangjue-ui-atelier` | **Date**: 2026-12-23 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-huangjue-ui-atelier/spec.md`

## Summary

构建全场景通用、桌面与移动端优先的跨宿主高定设计技能包 `huangjue-ui-atelier`。采用“轻量主入口路由（`SKILL.md` ≤ 150 行）+ 五大按需加载专业参考手册（设计契约与中英混排标尺、四大审美预设、桌面与移动物理交互规约、多技术栈映射、总监调音与双视口走查）+ 两个零外部依赖 Python 标准库工具脚本（`export_tokens.py` 多平台设计令牌导出器与 `audit_ui_code.py` 去 AI 味及跨端隐患静态扫描器）”的分层架构，确保在无付费 API 依赖的条件下稳定产出兼具商业辨识度与端侧原生手感的软件界面。

## Technical Context

**Language/Version**: Markdown（CommonMark / GFM）+ Python 3.10+（仅使用标准库）

**Primary Dependencies**: 零第三方运行时依赖（仅依赖 Python 标准库 `argparse`、`json`、`pathlib`、`re`、`sys`、`dataclasses`、`unicodedata`）

**Storage**: 本地文件系统（读取与产出项目级 `DESIGN.md`、多格式设计令牌文件及 JSON/文本审计报告）

**Testing**: Python 标准库 `unittest` 自动化测试套件 + 通用 Agent Skill 静态质量校验器（`--public --strict --weak-model --universal`）

**Target Platform**: 跨平台（Windows / macOS / Linux）及所有支持标准 `SKILL.md` 的通用 AI 编码宿主；赋能产出的目标软件覆盖桌面客户端（Web 工作台 / Electron / Tauri / 原生桌面）、移动端（iOS / Android / Flutter / React Native / 微信小程序 / H5）及品牌网页

**Project Type**: AI Agent Skill Package + Deterministic CLI Helper Tools

**Performance Goals**: `SKILL.md` 首次加载估算正文 Token ≤ 1,800；`audit_ui_code.py` 扫描 100 个前端/客户端组件文件耗时 < 1 秒；`export_tokens.py` 令牌生成耗时 < 200ms

**Constraints**: `SKILL.md` 总行数 ≤ 150 行、标题深度 ≤ 3、单节 ≤ 70 行；超过 200 行的 `references/*.md` 必须具备 `## 目录`；严禁包含宿主锁定要求、个人本机路径、明文密钥或未完成占位标记

**Scale/Scope**: 1 个主技能入口（5 大工作模式）、1 份公开发布级 `README.md`、5 份高内聚参考文档（覆盖 4 套明暗双主题审美预设、双端物理规约与 3 类技术栈生态映射）、2 个跨平台 CLI 脚本及配套自动化回归测试集

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| 宪章核心原则 | 计划阶段合规评估 | 状态 |
| :--- | :--- | :---: |
| **I. 契约先行与反套路红线** | `SKILL.md` 将 `DESIGN.md` 确立/读取设为前置门禁；新建模式强制执行“布局构思 + 反模板自审”两阶段流程；`references/design-contract.md` 与 `scripts/audit_ui_code.py` 双重封杀蓝紫霓虹渐变、Emoji 图标、套娃卡片与虚假统计指标。 | PASS |
| **II. 跨宿主通用与零外部重依赖** | 全包采用宿主中立表述；两个脚本仅使用 Python 3.10+ 标准库；不依赖任何收费生图服务；浏览器截图验收内置无预览环境下的优雅降级核查路径。 | PASS |
| **III. 端侧物理规约与中英混排优先** | 设立独立 `references/desktop-and-mobile.md` 约束窗口拖拽/多栏/键盘焦点与安全区/`44pt` 触控热区/拇指操作带；`references/design-contract.md` 固化中英混排标尺、`tabular-nums` 与 7 态交互闭环。 | PASS |
| **IV. 渐进式披露与弱模型高可读性** | `SKILL.md` 严格控制在 150 行内，仅做意图分流与阶段路由；5 份参考文档职责正交、无重复段落，长文档强制配备 `## 目录` 锚点导航。 | PASS |
| **V. 确定性程序兜底与视觉闭环验收** | `audit_ui_code.py` 机械扫描 6 类客观违规并支持 `--json` 输出；`references/steering-and-audit.md` 规范桌面 `1440px` 与移动 `375px` 双视口真实渲染走查及五种总监调音动作。 | PASS |

*Phase 1 设计后复核结论*：所有数据实体、CLI 契约与目录分层均严格满足宪章五项原则与质量门禁，无任何违规豁免项。

## Project Structure

### Documentation (this feature)

```text
specs/001-huangjue-ui-atelier/
├── plan.md                          # 技术实现计划（本文件）
├── research.md                      # Phase 0 架构、校验门禁与扫描规则研究
├── data-model.md                    # Phase 1 预设、令牌、契约与审计报告数据模型
├── quickstart.md                    # Phase 1 端到端运行与验收操作指南
├── contracts/
│   ├── cli-contracts.md             # export_tokens.py 与 audit_ui_code.py 命令行接口契约
│   └── design-md-contract.md        # 目标项目 DESIGN.md 语义与结构契约
└── tasks.md                         # Phase 2 依赖有序任务清单（由 /speckit-tasks 生成）
```

### Source Code (repository root)

```text
.gitignore                           # 仓库级忽略规则（Python 缓存、临时测试产物）

huangjue-ui-atelier/                 # 可直接分发/安装的独立通用 Skill 包根目录
├── SKILL.md                         # 主入口（≤150 行，5 大模式路由、顺序与停止条件）
├── README.md                        # 面向使用者的价值说明、安装、配置、兼容性与隐私边界
├── references/
│   ├── design-contract.md           # DESIGN.md 规范、中英混排黄金标尺、7 态交互与反 AI 味红线
│   ├── presets.md                   # 四大审美预设完整参数字典（明暗双主题、字阶、空间、动效）
│   ├── desktop-and-mobile.md        # 桌面端与移动端物理交互规约矩阵及双端差异检查点
│   ├── stack-adapters.md            # Web/Electron/Tauri、Flutter/RN/小程序、HIG/M3 落地映射
│   └── steering-and-audit.md        # 五大总监调音动作细则与双视口视觉闭环验收流程
└── scripts/
    ├── export_tokens.py             # 四大预设与多端设计令牌导出工具（CSS/Tailwind/JSON/Client）
    └── audit_ui_code.py             # 去 AI 味、魔法间距、视口与无障碍静态代码审计工具

tests/                               # 仓库级自动化回归测试与正反例样本夹具
├── __init__.py                      # 测试包初始化入口
├── fixtures/
│   ├── bad_ai_slop_sample.tsx       # 含 Emoji 图标、霓虹渐变、死黑背景、魔法间距等违规反例
│   └── clean_atelier_sample.tsx     # 符合设计令牌、无障碍与双端规约的合规正例
├── test_export_tokens.py            # export_tokens.py 多预设、多格式输出与参数校验单测
└── test_audit_ui_code.py            # audit_ui_code.py 检出率、误报率与 JSON 契约单测
```

**Structure Decision**: 采用“顶层纯净 Skill 目录（`huangjue-ui-atelier/`）+ 仓库级测试目录（`tests/`）”布局。`huangjue-ui-atelier/` 内部完全遵循通用 Agent Skill 标准目录结构，可直接软链、复制或通过 GitHub 仓库由 `npx skills add` 安装；`tests/` 隔离违规反例夹具，保障技能包本身零冗余、高洁净。

## Complexity Tracking

无宪章偏离项，无需填写复杂度豁免。
