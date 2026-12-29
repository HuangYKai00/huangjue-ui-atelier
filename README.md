# Huangjue UI Atelier

简体中文 · [English](./README.en.md)

给 AI 编码智能体用的 **UI/UX 设计与实现技能**（`v2.5.0`）。面向中文桌面工作台、移动应用、小程序和 Web 界面，用 `DESIGN.md` 固定项目的设计规则，再把这些规则落到组件、页面和验收里。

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

## 深入使用

- [完整用法与 CLI 示例](huangjue-ui-atelier/README.md)
- [技能入口与各模式的交付规则](huangjue-ui-atelier/SKILL.md)
- [八种设计预设](huangjue-ui-atelier/references/presets.md) · [组件库与图标库选型](huangjue-ui-atelier/references/stack-adapters.md) · [桌面与移动规约](huangjue-ui-atelier/references/desktop-and-mobile.md) · [走查与审计](huangjue-ui-atelier/references/steering-and-audit.md)
- [三组标准 A/B 对照评估基准](evals/README.md) · [MIT 许可证](LICENSE)
