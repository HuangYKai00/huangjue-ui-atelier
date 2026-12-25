# Huangjue UI Atelier Workspace (`huangjue-ui-atelier`)

全场景通用、桌面端与移动端优先的高定软件 UI/UX 设计与前端实现技能仓库（当前版本：`v2.2.0`）。

## 仓库目录结构

- **[`huangjue-ui-atelier/`](huangjue-ui-atelier/README.md)**：核心可安装 Agent Skill 包
  - [`SKILL.md`](huangjue-ui-atelier/SKILL.md)：技能主入口与五种工作模式（`init` / `build` / `steer` / `reconstruct` / `audit`）
  - [`scripts/resolve_blueprint.py`](huangjue-ui-atelier/scripts/resolve_blueprint.py)：确定性业务蓝图路由与单模块 CSS 物理切片引擎（Code-as-Router，消除多风格串味与整库盲读）
  - [`scripts/export_tokens.py`](huangjue-ui-atelier/scripts/export_tokens.py)：八大正交审美预设与跨平台令牌导出器（`css` / `tailwind` / `json` / `client`）
  - [`scripts/audit_ui_code.py`](huangjue-ui-atelier/scripts/audit_ui_code.py)：零依赖静态去 AI 味、魔法间距与跨端可访问性扫描器
  - [`assets/atelier-craft.css`](huangjue-ui-atelier/assets/atelier-craft.css)：七大互斥表面光学与阻尼微交互原语库（`Module A`–`Module G`）
  - `references/`：设计契约、八大预设字典、16 类行业版式抽屉、全链路流程与成套多页面同构架构、双端物理规约、多技术栈适配与总监级调音走查手册
- **[`tests/`](tests/)**：自动化回归测试套件（覆盖令牌导出、静态代码审计、确定性蓝图路由及跨文档零漂移一致性校验）
- **[`specs/001-huangjue-ui-atelier/`](specs/001-huangjue-ui-atelier/spec.md)**：基于 GitHub Spec Kit 的需求规格、架构计划与契约文档

## 快速安装与验证

```bash
# 通过 skills CLI 安装
npx skills add https://github.com/HuangYKai00/huangjue-ui-atelier

# 运行本地全套自动化回归单测（仅需 Python 3.10+ 标准库）
python -m unittest discover -s tests -v
```

完整使用说明与命令行参数请参见 [`huangjue-ui-atelier/README.md`](huangjue-ui-atelier/README.md)。
