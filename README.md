# Huangjue UI Atelier

简体中文 · [English](./README.en.md)

给 AI 编码智能体用的 **UI/UX 设计与实现技能**（`v2.6.0`）。面向中文桌面工作台、移动应用、小程序和 Web 界面，用 `DESIGN.md` 固定项目的设计规则，再把这些规则落到组件、页面和验收里。

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="Huangjue UI Atelier。使用 frosted-airy 预设和 Module B 的桌面笔记工作台蓝图：单条导航轨、两列底边齐平的五块区域，以及深色行动区。">
</p>

## 看一次蓝图选型

以 **三栏 AI 笔记和任务管理桌面软件** 为例，路由脚本选中 `ai-notes-workbench` 蓝图、`frosted-airy` 预设和 `Module B` 材质规则。首图按这个结果画出了单条导航轨与两列卡片，左列放配置、快捷操作和任务队列，右列放主舞台和行动区。

<details>
<summary>在本地复现这次选型</summary>

在仓库根目录运行。脚本需要 Python 3.10+，只用标准库。

```bash
python huangjue-ui-atelier/scripts/resolve_blueprint.py --query "三栏 AI 笔记和任务管理桌面软件" --json
```

输出还会列出适合的组件库、图标库、端侧交互约束和需要阅读的设计规则。

</details>

## 快速开始

在要设计的项目目录运行。安装需要 Node.js 22.20+，内置脚本需要 Python 3.10+。

```bash
npx skills add HuangYKai00/huangjue-ui-atelier --skill huangjue-ui-atelier
```

选择你的编码智能体，然后在该项目的对话里试试这条任务。

> 用 `huangjue-ui-atelier` 为三栏 AI 笔记工作台建立桌面端设计契约。先确定蓝图和预设，交付 `DESIGN.md` 与 CSS 设计令牌。

已经有界面时，也可以直接指定页面、希望调整的地方，以及需要保留的交互。

## 五种工作模式

| 模式 | 什么时候用 | 得到什么 |
| --- | --- | --- |
| `init` · 立规 | 新项目需要统一设计规则 | `DESIGN.md` 和设计令牌 |
| `build` · 新建 | 要实现一个新的页面或流程 | 按端侧规格实现的界面与组件状态 |
| `steer` · 调音 | 已有界面需要调整层级、密度或触控 | 保留业务行为的视觉与交互改进 |
| `reconstruct` · 重构 | 有参考图，需要借鉴风格或按图实现 | 根据参考目标重构的界面 |
| `audit` · 体检 | 要排查排版、导航、控件或无障碍问题 | 按严重程度排序的问题清单 |

在立规和新建时，蓝图会结合业务与端侧选定一套预设及配套材质。设计令牌可导出为 CSS、Tailwind、JSON 或客户端主题常量。界面实现后，先做严格静态检查，有浏览器工具时再按目标视口检查实际效果。

## 同模型 Codex 真实 A/B 实测对比

使用**同一个 Codex 模型（`gpt-6.3-astra`）**、**同一套「星海智造企业合规与资质资料库」离线需求**（3 类 12 份档案分页、筛选与空态重置、跨页持久勾选、真实 UTF-8 BOM CSV 下载、键盘 `Tab / Esc` 操作），分别在关闭与开启本技能下独立生成并在真实浏览器（`1440×900`）实测：

| 关闭 Skill（`without-skill`） | 开启 Skill（`with-skill` · `frosted-airy` + `Module B`） |
| --- | --- |
| ![关闭 Skill 实测截图](./evals/showcase/screenshots/without-skill-overview.png) | ![开启 Skill 实测截图](./evals/showcase/screenshots/with-skill-overview.png) |
| ![关闭 Skill 详情弹窗态](./evals/showcase/screenshots/without-skill-interaction.png) | ![开启 Skill 跨页勾选与常驻检视态](./evals/showcase/screenshots/with-skill-interaction.png) |

- **交互与导出实测**：两组均通过分类/关键词过滤、跨页勾选保留、键盘 `Tab / Esc` 及 CSV 实际下载字节校验；开启 Skill 组额外提供**非阻塞右侧常驻主从检视台**（免去弹窗遮挡主表反复开关）、**列表/网格双视图切换**以及跨页已选提示（`已选 3 份（1 份不在本页）`）。
- **无障碍对比度与工程规范**：关闭 Skill 组存在 **4 处文字对比度低于 `4.5:1`**（最低 `3.74:1`）、1 处纯图标按钮缺失静态 `aria-label` 及 31 处非标尺魔法间距；开启 Skill 组全页 **77 处可见文本对比度 100% 达标（最低 `5.39:1`）**，且 `audit_ui_code.py --strict` **0 错误、0 警告**通过。完整页面源码与复现脚本见 [`evals/README.md`](./evals/README.md)。

## 深入使用

- [完整用法与 CLI 示例](huangjue-ui-atelier/README.md)
- [技能入口与各模式的交付规则](huangjue-ui-atelier/SKILL.md)
- [八种设计预设](huangjue-ui-atelier/references/presets.md) · [组件库与图标库选型](huangjue-ui-atelier/references/stack-adapters.md) · [桌面与移动规约](huangjue-ui-atelier/references/desktop-and-mobile.md) · [走查与审计](huangjue-ui-atelier/references/steering-and-audit.md)
- [三组标准 A/B 对照评估基准](evals/README.md) · [MIT 许可证](LICENSE)
