# CLI Contracts: `export_tokens.py` & `audit_ui_code.py`

**Feature**: `001-huangjue-ui-atelier`  
**Runtime**: Python 3.10+（仅标准库，跨 Windows / macOS / Linux）

---

## 1. 设计令牌导出工具：`huangjue-ui-atelier/scripts/export_tokens.py`

### 用途
读取四大内置审美预设（支持自定义主色覆盖），生成可直接写入业务仓库的标准化多端设计令牌文件或标准输出文本。

### 命令签名

```text
python huangjue-ui-atelier/scripts/export_tokens.py \
  [--preset {precision-tool,fluid-consumer,dense-cockpit,editorial-narrative}] \
  [--format {css,tailwind,json,client}] \
  [--accent <#RRGGBB>] \
  [--output <filepath>] \
  [--list] \
  [--json]
```

### 参数契约

| 参数 | 必填 | 默认值 | 说明 |
| :--- | :---: | :--- | :--- |
| `--list` | 否 | `false` | 列出全部 4 套内置预设 ID、中文名称、三维气质参数与推荐端侧场景（支持搭配 `--json`），随后退出 |
| `--preset` | 否 | `precision-tool` | 选择预设 ID；当传入未知预设时返回退出码 `2` 并提示可选枚举 |
| `--format` | 否 | `css` | 输出格式：`css`（含 `:root` 与 `[data-theme="dark"]` / `.dark` 的 CSS 变量）、`tailwind`（Tailwind 主题映射配置）、`json`（结构化设计令牌 JSON）、`client`（Flutter Dart 常量与 React Native TypeScript 主题对象组合模板） |
| `--accent` | 否 | 预设自带主色 | 可选的品牌点缀色 `#RRGGBB` 覆盖；若传入 `#000000` 或非法十六进制色值，返回退出码 `2` 并给出可读错误提示 |
| `--output` | 否 | 标准输出 `stdout` | 指定写入目标文件路径（自动创建父目录，UTF-8 编码无 BOM） |
| `--json` | 否 | `false` | 以结构化 UTF-8 JSON 输出预设清单（搭配 `--list`）或导出结果元信息与令牌内容，满足 Agent 程序化解析需求 |

### 退出码契约
- `0`：导出或列表查询成功
- `2`：命令行参数非法（未知预设、未知格式、非法 `--accent` 色值）
- `1`：目标路径写入失败等文件系统错误

---

## 2. 静态界面审计工具：`huangjue-ui-atelier/scripts/audit_ui_code.py`

### 用途
对前端、桌面端或移动端 UI 代码文件/目录执行确定性“去 AI 味”、空间标尺与跨端可访问性扫描。

### 命令签名

```text
python huangjue-ui-atelier/scripts/audit_ui_code.py <target_path> \
  [--strict] \
  [--json] \
  [--exclude <dir1,dir2,...>]
```

### 参数契约

| 参数 | 必填 | 默认值 | 说明 |
| :--- | :---: | :--- | :--- |
| `target_path` | 是 | 无 | 待扫描的单个 UI 源码文件或项目目录路径（默认递归扫描 `.html`, `.css`, `.scss`, `.jsx`, `.tsx`, `.vue`, `.svelte`, `.dart`, `.wxml`, `.wxss`） |
| `--strict` | 否 | `false` | 严格模式：任何 `warning` 级别问题也使报告 `passed` 变为 `false` 并返回非零退出码 |
| `--json` | 否 | `false` | 以 UTF-8 JSON 格式输出完整 `AuditReport` 对象，便于 Agent 程序化解析 |
| `--exclude` | 否 | `.git,node_modules,dist,build,.next,.venv,__pycache__` | 额外跳过的目录名称列表（逗号分隔） |

### JSON 输出 Schema（`--json`）

```json
{
  "target": "src/components",
  "passed": false,
  "strict": false,
  "summary": {
    "scanned_files": 4,
    "errors": 2,
    "warnings": 1,
    "by_rule": {
      "anti-slop.emoji-icon": 1,
      "anti-slop.neon-gradient": 1,
      "token.magic-spacing": 1
    }
  },
  "diagnostics": [
    {
      "rule_id": "anti-slop.emoji-icon",
      "severity": "error",
      "file": "Dashboard.tsx",
      "line": 24,
      "message": "检测到 UI 界面文本包含 Emoji 图标字符，请替换为统一线框矢量图标（如 Lucide / Phosphor）。"
    }
  ]
}
```

### 退出码契约
- `0`：扫描通过（默认模式下 `errors == 0`；`--strict` 模式下 `errors == 0` 且 `warnings == 0`）
- `1`：检出阻塞问题（`passed == false`）
- `2`：`target_path` 不存在或命令行参数错误
