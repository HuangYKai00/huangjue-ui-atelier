---
name: huangjue-ui-atelier
description: 全场景通用、桌面端与移动端优先的高定软件 UI/UX 设计与实现技能。提供项目级 DESIGN.md 设计契约建立、多风格明暗双主题审美预设与跨端设计令牌导出、中英混排排版标尺、桌面与移动物理交互规约、两阶段去套路界面构建、参考图风格借鉴或还原、总监级语义调音及确定性去 AI 味静态代码审计。当用户要求设计或实现桌面软件、移动应用、小程序、管理后台或品牌网页界面，创建设计系统与主题变量，优化既有界面美感或排查 AI 味问题时使用。不用于纯后端业务逻辑、构建部署、依赖升级、普通插画海报绘制或无视觉改动的机械代码重构。
license: MIT
compatibility: 遵循通用 Agent Skill 规范，宿主中立；内置令牌导出与静态审计脚本仅使用 Python 3.10+ 标准库，支持 Windows、macOS 与 Linux，无需外部 API 密钥；浏览器实时渲染走查在无预览工具时自动优雅降级。
metadata:
  version: "2.6.0"
---

# Huangjue UI Atelier

面向全场景软件界面、并针对**中文桌面生产力软件与移动端应用**深度强化的设计与实现技能。**核心准则**：**业务效率、键盘可达性与 WCAG 2.2 AA 对比度（正文、辅助说明文字 `text-muted` 与主按钮对比度全量 `≥ 4.5:1`）优先级高于一切装饰偏好**；严格区分**生产视图模式（`production`，默认：零“设计评审版/虚构材料/TEST-001”元免责横幅，真实业务中的“未连接打印机 / 设备离线”状态正常展示）**与**沙盒原型模式（`prototype`：独立外部演示涉及打印/支付/写盘时，允许克制标明沙盒未连实体设备）**；按八大正交预设因品制宜选型，杜绝把所有软件套成同一种 Bento 模板。

脚本与参考资料路径均相对于本技能根目录解析。下文的 `<python>` 指环境中版本不低于 3.10 的 Python 解释器（Windows 常用 `python` 或 `py -3`，macOS 与 Linux 常用 `python3`）。

## 第一步：判定工作模式与按需加载

先从用户请求、仓库现状与传入截图判定本次任务所属模式，**只读取当前模式指向的参考资料**，不要一次性加载全部文档：

| 模式 | 适用场景 | 按需加载资源 | 默认交付与停止点 |
| --- | --- | --- | --- |
| **1. 立规 (`init`)** | 定基调、选组件/图标库、导主题变量 | `scripts/resolve_blueprint.py`、[设计契约](references/design-contract.md)、[预设字典](references/presets.md)、[组件与图标选型](references/stack-adapters.md)、`scripts/export_tokens.py` | 落盘 `DESIGN.md` 与设计令牌 |
| **2. 新建 (`build`)** | 实现桌面、移动/小程序、网页或硬件屏 | `scripts/resolve_blueprint.py`、[黄金骨架](references/golden-skeletons.md)，再按路由定位读 [预设](references/presets.md) / [质感版式](references/craft-recipes.md) / [全链路流](references/product-flows-and-cohesion.md) / [双端规约](references/desktop-and-mobile.md) / [设计契约](references/design-contract.md) / [技术栈](references/stack-adapters.md) | 落实业务视觉主角并零警告交付 |
| **3. 调音 (`steer`)** | 界面拉高质感、降噪、增张力或紧凑化 | [总监调音与走查](references/steering-and-audit.md)、[黄金骨架](references/golden-skeletons.md)、[质感版式](references/craft-recipes.md) | 无损业务逻辑下完成视觉升级 |
| **4. 重构 (`reconstruct`)** | 按参考截图借鉴风格或 1:1 还原 | [总监调音与走查](references/steering-and-audit.md)、[黄金骨架](references/golden-skeletons.md)、[双端规约](references/desktop-and-mobile.md) | 区分借风格与还原后交付代码 |
| **5. 体检 (`audit`)** | 排查 AI 味、扁平寡淡或无障碍隐患 | `scripts/audit_ui_code.py`、[总监调音与走查](references/steering-and-audit.md) | 输出分级报告（未授权修改时不改码） |

## 第二步：业务语境推导与静默准备纪律

1. **存量继承 vs 破旧立新防克隆锚定（Anti-Sibling-Cloning）**：局部改动现有生产组件时继承项目既有 `DESIGN.md` 与令牌；**凡新建“独立界面 / 新原型 / 重新设计 / 换风格”时自动进入破旧立新模式（Clean-Slate）**——① **严禁读取或抄袭仓库内历史旧原型目录（如 `prototype* / demo* / 旧版原型`）的 DOM/CSS/JS 骨架换皮交差**，只从业务需求规格推导全新架构；② 忽略旧视觉规范，强制消费新导出的 `tokens.css` 核心语义变量。
2. **最小打扰确认**：信息足够时直接执行；仅当“业务主体不明、目标载体（桌面 vs 移动）未知或覆盖现有设计存在风险”时，集中一次提问不超过 3 项。
3. **确定性蓝图路由（消除风格混搭与整库盲读）**：在 `init` 或 `build` 选型前，先运行零依赖路由引擎锁定**唯一预设、唯一允许的 CSS 光学模块（`Module A–G`）、语境豁免白名单与最小阅读章节**，严禁跨模块混搭冲突材质：
   ```text
   <python> scripts/resolve_blueprint.py --query "<业务与端侧描述>" --include-css
   ```

## 第三步：核心执行流程

### 模式 1：立规契约 (`init`)

1. 读取 [预设字典](references/presets.md) 结合业务定位选定或定制基准色板与圆角/密度刻度（严禁死黑 `#000000` 或刺眼赛博霓虹渐变）。
2. 运行令牌导出脚本生成目标平台样式常量（支持 `css`、`tailwind`、`json`、`client` 四种格式及 `--json` 元数据输出）：
   ```text
   <python> scripts/export_tokens.py --preset precision-tool --format css --output <项目令牌路径>
   ```
3. 按 [设计契约](references/design-contract.md) 在目标项目根目录写入或无损增量更新 `DESIGN.md`，确保零未替换占位符。

### 模式 2：新建构建 (`build`) —— 语境驱动的两阶段（Two-Pass）

1. **Pass 1（蓝图锁定、场景化构图与无障碍优先）**：运行 `scripts/resolve_blueprint.py` 锁定预设与唯一光学模块，按路由按需阅读对应章节（**仅 `frosted-airy` Bento 蓝图读取 [黄金骨架](references/golden-skeletons.md) 采用 4～6 卡等高 Bento 与深色重心卡；瑞士单功能 `precision-tool`、高密度监控舱 `dense-cockpit`、报刊静奢 `editorial-narrative`、深空 `immersive-void` 等严格遵循各自独立版式，严禁强套 Bento 造成千篇一律**）：
   - **生产模式 vs 沙盒原型模式**：默认 `production` 模式零元免责标语（模拟边界写入说明文档）；若用户明确要求外部沙盒演示或涉及打印/支付防误判提示，切换 `prototype` 模式用克制状态条如实提示未连真实设备，两种模式均禁用 `FORMAT SETTINGS` 等全大写英文 `.eyebrow` 复读眉标。
   - **正交单轨导航与深浅路径分级**：**严禁左轨与顶栏重复绑定同一组一级路由**；**扁平一级视图严禁左上角塞 `工作空间 /` 机械假面包屑**或有侧轨时重复堆砌 `.wordmark` 软件名顶条（3 层以上深目录/文档树钻取可正常使用语义路径导航）。
   - **桌面恒定视口壳层**：桌面侧轨工作台外层使用 `.atelier-desktop-shell`（锁定 `height: 100dvh; overflow: hidden`，水平居中用 `margin: 0 auto` 而非四向 `margin: auto`），确保切页与增减列表时窗口不忽长忽短；若选用 Bento 双列则启用 `.atelier-bento-columns` 底边齐平。
   - **控件一致性、光学图标与像素对齐**：桌面高定界面统一自定义浮层与 `.atelier-check`（移动端原生选择器或高无障碍表单可按场景豁免）；导航与操作键必配开源图标库或圆角双色调 `<svg>`（禁删光图标或单字 `文/W/＋` 冒充）；复选框 `<label>` 加 `.atelier-check-label` 对齐中轴；激活行用 `.atelier-active-row` 均匀微底色（禁左侧 `border-left/inset` 月牙色块条）。
2. **Pass 2（单模块原语注入与主从直觉交互精修）**：运行 `scripts/export_tokens.py` 导出预设令牌，注入 `resolve_blueprint.py --include-css` 切片出的**单一光学模块**；所有“左列表 + 右舞台”界面支持**整行点击切换预览 + 当前激活行高亮**，舞台形态随对象真实类型动态切换，并在 `.atelier-canvas-toolbar` 中提供真实可交互控件（缩放/分页/对比）与 `.atelier-inspector-chip` 属性微浮标。
3. 构建完成后自动衔接**第四步验收门禁**，修完阻塞项再交付。

### 模式 3 & 4：总监调音 (`steer`) 与参考重构 (`reconstruct`)

1. **总监调音**：按 [总监调音与走查](references/steering-and-audit.md) 将用户诉求映射为 `quieter`（降噪克制）、`bolder`（增强张力）、`polish`（光学与对齐精修）、`compact`（高密度紧凑化）或 `touch-fit`（移动端触控适配）的定量调整，严禁误删业务字段与事件绑定。
2. **参考重构**：先确认是**借鉴风格**（只提取参考图的光影材质比例、色彩冷暖关系与留白节奏，按当前业务重新设计，绝不生搬无关业务组件）还是**精准还原**（锁定空间网格比例、切分代码控件与独立素材后逐区实现）。

## 第四步：确定性扫描与双视口验收门禁（所有写码任务必经）

1. **静态严格基线扫描（`--strict` 门禁，支持 `--mode prototype` 与 `--allow-native-controls` 场景开关）**：对目标 UI 文件或非空源码目录运行零依赖审计（空目录自动判败阻断；Emoji 检查精准区分 UI 功能图标误用与聊天/正文合法语料）：
   ```text
   <python> scripts/audit_ui_code.py <目标文件或目录> --strict --json
   ```
   检出阻塞项时须修复至 `passed: true` 后再进入下一步。**注意：静态零警告仅代表通过确定性代码基线，不等同于界面视觉层级或交互体验没有问题**，必须衔接下方视口与键盘走查。
2. **双视口视觉闭环（支持优雅降级）**：
   - 若宿主具备本地预览与浏览器截图能力：在目标逻辑视口（桌面端 `1440×900`、移动端 `375×812`）实际渲染截图，对照 [总监调音与走查](references/steering-and-audit.md) 检查文字重叠、横向溢出、触控热区与视觉重心，修正偏差后交付。
   - 若宿主无浏览器渲染能力：如实说明已完成静态代码审计、未执行实时画面截图，并附带针对本次界面的 3～5 条关键人工视觉核验点，严禁伪造“已截图验证”结论。

## 交付与阶段延伸规范

交付时保持简明：列出创建/修改的文件路径、基于该业务做出的视觉方向与材质取舍、静态审计结果及已验证/未验证的视口范围。阶段性交付末尾可提供不超过 3 条贴合当前状态的下一步延伸选项（第一条标“推荐”，写明预期收益与大致代价），由用户按需选择。
