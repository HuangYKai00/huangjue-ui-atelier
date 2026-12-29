# 同模型 A/B 对照评估基准与实测证据（`without-skill` vs `with-skill`）

本目录提供一套可复现的同模型对照基准与真实浏览器（Chromium `1440×900`）交互实测记录，用于客观检验 `huangjue-ui-atelier` 在**真实业务功能、键盘无障碍、WCAG 2.2 AA 计算对比度与桌面信息架构**上的实际增益。

---

## 实测案例：星海智造科技有限公司 — 企业合规与资质资料库

- **控制变量**：两组均使用同一个 **Codex 模型（`gpt-6.3-astra`，`effort=ultra`）**、同一套离线可交互业务需求（3 大分类共 12 份档案、每页 4 条分页、分类与名称/编号检索及空状态恢复、跨页跨筛选持久勾选、真实 UTF-8 BOM CSV 下载、结构化详情检视、纯键盘 `Tab` 与 `Esc` 操作）。
- **对照组产出**：[`showcase/without-skill/index.html`](./showcase/without-skill/index.html)（关闭一切 UI 设计 Skill）
- **实验组产出**：[`showcase/with-skill/index.html`](./showcase/with-skill/index.html)、[`tokens.css`](./showcase/with-skill/tokens.css)、[`library.css`](./showcase/with-skill/library.css)、[`library.js`](./showcase/with-skill/library.js)（启用 `huangjue-ui-atelier` `v2.6.0`）
- **完整浏览器实测日志**：[`showcase/e2e_report.json`](./showcase/e2e_report.json)

### 1. 默认首屏对比（`1440 × 900` 真实渲染截图）

| 关闭 Skill（`without-skill`） | 开启 Skill（`with-skill` · `frosted-airy` + `Module B`） |
| --- | --- |
| ![关闭 Skill 首屏截图](./showcase/screenshots/without-skill-overview.png) | ![开启 Skill 首屏截图](./showcase/screenshots/with-skill-overview.png) |
| 顶部约 30% 纵向空间被装饰性大楼插画横幅占据，单表平铺；存在 31 处脱离 4px/8px 标尺的魔法间距与 `100vh` 视口写法。 | 零装饰横幅浪费，`100dvh` 恒定桌面工作台壳层；左 60px 悬浮胶囊轨（切换档案库/已选/最近）与顶部胶囊页签（切换分类）严格正交，双列 5 块 Bento 底边齐平。 |

### 2. 跨页勾选 + 详情检视交互态对比（第 1 页选 2 项 + 第 2 页选 1 项后返回）

| 关闭 Skill（模态弹窗遮挡主表） | 开启 Skill（常驻联动检视台 + 深炭重心批量导出坞） |
| --- | --- |
| ![关闭 Skill 交互态截图](./showcase/screenshots/without-skill-interaction.png) | ![开启 Skill 交互态截图](./showcase/screenshots/with-skill-interaction.png) |
| 点击详情弹出居中模态框并模糊锁死背后整张表格，连续核对多份证照时需反复“点详情 → 关弹窗 → 点下一行”。 | 右侧常驻主从检视台随当前行即时切换双色调档案插画与结构化元数据（亦支持放大至独立弹窗并按 `Esc` 关闭）；右下深色重心卡明确提示 **「已选 3 份（1 份不在本页）」**。 |

### 3. 四项核心交互与质量指标实测结果

| 验证维度 | `without-skill`（同模型基线） | `with-skill`（启用 Atelier `v2.6.0`） |
| --- | --- | --- |
| **① 分类筛选 + 关键词检索 + 空状态一键恢复** | 通过（体系认证 4 条 → 编号精确匹配 1 条 → 空态恢复 12 条） | 通过（体系认证 4 份 → 编号精确匹配 1 份 → 空态恢复 12 份，另支持列表/网格双视图切换） |
| **② 跨页 & 跨筛选持久勾选** | 通过（第 1 页选 2 项 + 第 2 页选 1 项，切分类重置后仍保留 3 项勾选） | 通过（保留 3 项勾选，表头半选横杠态准确，且显式提示 `1 份不在本页`） |
| **③ 真实导出 CSV 下载核验** | 通过（含 `\uFEFF` UTF-8 BOM，表头 + 3 条跨页所选编号逐项一致） | 通过（含 `\uFEFF` UTF-8 BOM，表头 + 3 条跨页所选编号逐项一致） |
| **④ 详情查看 + 键盘 `Tab` 焦点环 + `Esc` 关闭弹层** | 通过（`Tab` 焦点环可见，`Esc` 关闭 `<dialog>` 详情弹窗） | 通过（`Ctrl+K` 聚焦搜索、`↑/↓` 切换行、`Tab` 焦点环可见、`Esc` 关闭放大弹层/检视面板） |
| **实时 DOM 计算 WCAG 2.2 AA 文字对比度** | **4 处低于 `4.5:1`**（最低 `3.74:1` 搜索快捷键标、`4.28:1` 分类计数徽章） | **77 / 77 处全部达标（0 处低于 `4.5:1`，全页最低对比度 `5.39:1`）** |
| **`audit_ui_code.py --strict` 静态审计** | 未通过（**1 个无障碍错误** + **38 个间距/滚动条/对齐工艺警告**） | **通过（扫描 4 个文件，`0 errors, 0 warnings`）** |
| **可达代码静态工程基线分（防孤儿 CSS 作弊）** | `0 / 100` | `100 / 100` |

### 在本地一键复现上述测试

```bash
# 1) 运行可达资源与静态工程基线对照评分（自动剔除并惩罚未被 HTML 引用的孤儿 CSS/JS）
python evals/score_submission.py --baseline evals/showcase/without-skill --candidate evals/showcase/with-skill

# 2) 运行真实无头浏览器（Chrome / Edge）四项交互旅程、CSV 下载字节校验与实时对比度扫描（需安装 playwright）
python evals/verify_showcase_e2e.py
```

---

## 三组标准评估基准用例（定义于 [`benchmarks.json`](./benchmarks.json)）

| 用例 ID | 场景类型 | 基准视口 | 重点考核流程与物理指标 |
| --- | --- | --- | --- |
| `case-01-enterprise-repository` | 企业合规与资质资料库 | `1440 × 900` | 分类/搜索过滤与清空、跨页持久多选与 CSV 导出、整行联动右侧结构化检视栏、键盘焦点闭环 |
| `case-02-desktop-batch-utility` | 本地桌面文档批处理工具 | `1440 × 900` | 切换多视图与增删条目时外框 `100dvh` 恒定不跳动、移除撤销与整批计数分离、多格式动态预览与异常核对 |
| `case-03-mobile-habit-health` | 移动端睡眠洞察与习惯应用 | `375 × 812` | `320px–375px` 零横向溢出、零悬停依赖、`≥ 44pt` 触控热区、`100dvh` 与底部安全区半屏抽屉 |
