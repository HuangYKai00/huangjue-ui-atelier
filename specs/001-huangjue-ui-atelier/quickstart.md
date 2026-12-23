# Quickstart & Validation Guide: `huangjue-ui-atelier`

**Feature**: `001-huangjue-ui-atelier`

本指南用于在实现完成后端到端验证 `huangjue-ui-atelier` 技能包的结构合规性、令牌导出能力、静态去 AI 味扫描准确率以及日常安装使用流程。

## 1. 前置环境要求

- 操作系统：Windows / macOS / Linux
- Python 3.10 或更高版本（仅使用标准库，无需 `pip install`）

## 2. 端到端验证步骤

### 步骤 A：验证技能包严格静态合规（零错误、零警告）

在仓库根目录运行通用 Agent Skill 质量校验器（启用公开 README、严格模式、弱模型可读性与跨宿主通用性四重门槛）：

```powershell
# Windows (PowerShell)
python "$env:USERPROFILE\.gemini\skills\oil-skill-creator\scripts\validate_skill.py" `
  .\huangjue-ui-atelier --public --strict --weak-model --universal
```

```bash
# macOS / Linux (POSIX Shell)
python3 "$HOME/.gemini/skills/oil-skill-creator/scripts/validate_skill.py" \
  ./huangjue-ui-atelier --public --strict --weak-model --universal
```

**预期结果**：输出 `PASS：0 个错误，0 个警告`，且 `SKILL.md` 总行数 ≤ 150 行。

### 步骤 B：验证四大审美预设查询与多平台设计令牌导出

```powershell
# 1. 查看内置四大审美预设清单
python .\huangjue-ui-atelier\scripts\export_tokens.py --list

# 2. 导出桌面精密工具风 CSS 变量与客户端（Flutter / React Native）主题令牌
python .\huangjue-ui-atelier\scripts\export_tokens.py --preset precision-tool --format css
python .\huangjue-ui-atelier\scripts\export_tokens.py --preset fluid-consumer --format client
```

**预期结果**：所有命令退出码均为 `0`，输出包含完整的明/暗双主题语义令牌、中英混排字体栈与 `tabular-nums` 规范，无 `#000000` 死黑背景或蓝紫霓虹渐变。

### 步骤 C：验证静态“去 AI 味”审计器检出率与零误报

```powershell
# 1. 扫描包含典型 AI 味的违规样本（预期退出码为 1，检出全部预设违规类别）
python .\huangjue-ui-atelier\scripts\audit_ui_code.py .\tests\fixtures\bad_ai_slop_sample.tsx --json

# 2. 扫描符合工坊规范的洁净样本（预期退出码为 0，0 错误 0 警告）
python .\huangjue-ui-atelier\scripts\audit_ui_code.py .\tests\fixtures\clean_atelier_sample.tsx --strict
```

### 步骤 D：运行仓库级自动化回归测试套件

```powershell
python -m unittest discover -s tests -v
```

**预期结果**：全部单元测试用例 `OK`，耗时 < 3 秒。

## 3. 本地安装与激活验证

验证通过后，可将 `huangjue-ui-atelier` 目录复制或软链接至本地通用技能目录（例如项目级 `.agents/skills/huangjue-ui-atelier` 或用户级全局技能目录），随后在新会话中用典型桌面端与移动端需求测试触发与产出表现。
