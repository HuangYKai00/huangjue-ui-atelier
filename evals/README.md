# 三组标准 A/B 对照评估基准（`without_skill` vs `with_skill`）

本目录提供一套可复现的同模型盲测对照基准，用于客观检验 `huangjue-ui-atelier` 在**企业资料库、本地桌面效率工具、移动端应用**三类典型产品上的实际工程与视觉增益，而非仅凭主观印象评判。

## 基准用例（定义于 [`benchmarks.json`](./benchmarks.json)）

| 用例 ID | 场景类型 | 基准视口 | 重点考核流程与物理指标 |
| --- | --- | --- | --- |
| `case-01-enterprise-repository` | 企业合规与资质资料库 | `1440 × 900` | 分类/搜索过滤与清空、多选上下文操作坞、整行联动右侧结构化检视栏、键盘焦点闭环 |
| `case-02-desktop-batch-utility` | 本地桌面文档批处理工具 | `1440 × 900` | 切换多视图与增删条目时外框 `100dvh` 恒定不跳动、移除撤销与整批计数分离、多格式动态预览与异常核对 |
| `case-03-mobile-habit-health` | 移动端睡眠洞察与习惯应用 | `375 × 812` | `320px–375px` 零横向溢出、零悬停依赖、`≥ 44pt` 触控热区、`100dvh` 与底部安全区半屏抽屉 |

## 怎样运行一次公平的同模型对照实验

1. **锁定同一模型与思考档位**，在两个完全隔离的空白工作目录（例如 `runs/case-01/without_skill` 与 `runs/case-01/with_skill`）中，分别发送 `benchmarks.json` 里完全相同的 `prompt`：
   - 对照组（`without_skill`）：不挂载 `huangjue-ui-atelier`；
   - 实验组（`with_skill`）：启用 `huangjue-ui-atelier`。
2. **运行确定性工程基线对照评分**（仅需 Python 3.10+ 标准库）：
   ```bash
   python evals/score_submission.py --baseline runs/case-01/without_skill --candidate runs/case-01/with_skill
   ```
3. **执行双视口真实渲染与任务流盲测**：
   - 在浏览器中分别以目标基准视口（桌面 `1440×900`、移动 `375×812`）截图并逐条走查 `benchmarks.json` 中的 `required_flows`；
   - 同时检查文字与按钮 WCAG 对比度（`≥ 4.5:1`）、纯键盘 `Tab / Enter / Esc` 完成主路径能力，以及跨 Tab 切换时的外框稳定性。
