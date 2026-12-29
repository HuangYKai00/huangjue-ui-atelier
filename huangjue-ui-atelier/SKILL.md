---
name: huangjue-ui-atelier
description: 全场景通用、桌面端与移动端优先的高定软件 UI/UX 设计与实现技能。提供项目级 DESIGN.md 设计契约建立、多风格明暗双主题审美预设与跨端设计令牌导出、中英混排排版标尺、桌面与移动物理交互规约、两阶段去套路界面构建、参考图风格借鉴或还原、总监级语义调音及确定性去 AI 味静态代码审计。当用户要求设计或实现桌面软件、移动应用、小程序、管理后台或品牌网页界面，创建设计系统与主题变量，优化既有界面美感或排查 AI 味问题时使用。不用于纯后端业务逻辑、构建部署、依赖升级、普通插画海报绘制或无视觉改动的机械代码重构。
license: MIT
compatibility: 遵循通用 Agent Skill 规范，宿主中立；内置令牌导出与静态审计脚本仅使用 Python 3.10+ 标准库，支持 Windows、macOS 与 Linux，无需外部 API 密钥；浏览器实时渲染走查在无预览工具时自动优雅降级。
metadata:
  version: "2.4.0"
---

# Huangjue UI Atelier

以一线商业作品级标准交付**直接供终端用户正式使用的生产版软件界面（Production View Layer）**。**最高准则**：无论请求称为“软件界面”还是“交互原型”，底层文件/数据库/外设驱动均视作由宿主层挂载，**绝对禁止在 UI 画面输出任何“设计评审版 / 交互体验 / 交互练习 / 演练内容 / 不会改动文件 / 版式示意 / TEST-001”等免责字样**（若项目宪章要求说明模拟边界，**只能写入 `README/使用说明.md` 文档，严禁进入软件 UI 像素**）；因品制宜选配多卡错落空气感 Bento、柔和液态玻璃或行业专属语言，彻底告别传统灰线框套框与“左右两大框一刀切”的呆板草稿感。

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

1. **Pass 1（蓝图锁定、正交单轨导航与等高 Bento 重构）**：运行 `scripts/resolve_blueprint.py` 锁定预设与模块，必读 [黄金骨架](references/golden-skeletons.md) 并落实六大通用铁律：
   - **正式生产界面与零英文眉标泛滥**：零免责/练习文字；中文界面卡片标题上方**严禁堆砌 `FORMAT SETTINGS` 等全大写英文 `.eyebrow` 翻译眉标**。
   - **正交单轨导航与左上角绝对清爽**：**严禁左胶囊轨与顶胶囊坞重复绑定同一组一级路由**；**严禁在左上角塞面包屑（`工作台 / ...`）**，且当左侧已有带品牌徽标的导航轨时，**主画布左上角严禁再摆“软件名/界面名 `.wordmark` 顶条”**；同屏严禁重复相同动作按钮。
   - **桌面刚性恒定视口壳层 & 双列等高 Bento**：桌面端外层壳体必须使用 `.atelier-desktop-shell`（刚性锁定 `height: 100dvh; overflow: hidden;`，**严禁只写 `min-height: 100dvh` 或在 Flex 子项写四向 `margin: auto` 导致切页/增删内容时整个软件外框与侧边轨忽长忽短、上下跳动**）；所有 Tab 页统一撑满固定壳体、仅卡片内部滚动区（`.atelier-thin-scroll`）局部滚动；双列启用 `.atelier-bento-columns`（`align-items: stretch`）使左右底边严丝合缝齐平。
   - **零原生控件、强制光学矢量图标、光学对齐与无左侧色块条**：全面禁用裸 `<select>`、`<datalist>`、原生 `date/color` 弹窗及无 `appearance: none` 的方框 `checkbox/radio`；**严禁为躲避图标审查而删光 `<svg>` 改用纯文字侧轨或单汉字 `文`/符号 `＋‹›` 冒充图标**（导航轨与功能键必配标准图标库或圆角双色调 `<svg>`）；所有复选框 `<label>` 与图文按钮必须显式启用 `.atelier-check-label`（`inline-flex + align-items: center`）保证光学中轴线对齐；列表激活/选中态统一使用 `.atelier-active-row` 整块均匀微底色或柔影托举，**严禁左侧加 `border-left` 或 `inset 3px 0` 月牙色块竖条**。
2. **Pass 2（单模块原语注入与主从直觉交互精修）**：运行 `scripts/export_tokens.py` 导出预设令牌，注入 `resolve_blueprint.py --include-css` 切片出的**单一光学模块**；所有“左列表 + 右舞台”界面支持**整行点击切换预览 + 当前激活行高亮**，舞台形态随对象真实类型动态切换，并在 `.atelier-canvas-toolbar` 中提供真实可交互控件（缩放/分页/对比）与 `.atelier-inspector-chip` 属性微浮标。
3. 构建完成后自动衔接**第四步验收门禁**，修完阻塞项再交付。

### 模式 3 & 4：总监调音 (`steer`) 与参考重构 (`reconstruct`)

1. **总监调音**：按 [总监调音与走查](references/steering-and-audit.md) 将用户诉求映射为 `quieter`（降噪克制）、`bolder`（增强张力）、`polish`（光学与对齐精修）、`compact`（高密度紧凑化）或 `touch-fit`（移动端触控适配）的定量调整，严禁误删业务字段与事件绑定。
2. **参考重构**：先确认是**借鉴风格**（只提取参考图的光影材质比例、色彩冷暖关系与留白节奏，按当前业务重新设计，绝不生搬无关业务组件）还是**精准还原**（锁定空间网格比例、切分代码控件与独立素材后逐区实现）。

## 第四步：确定性扫描与双视口验收门禁（所有写码任务必经）

1. **静态严格零警告扫描（`--strict` 硬门禁）**：对新增或修改的 UI 文件运行零依赖严格审计，机械硬拦截免责变体、`tokens.css` 架空、无矢量图标纯文字退化、左侧 `border-left/inset` 月牙色块条、桌面壳未锁高度忽长忽短与 `margin: auto` 垂直漂移、复选框 `<label>` 文字失齐、双重主导航、左上角面包屑/冗余软件名、英文 `.eyebrow` 眉标、`:nth-child` 乱刷色、原生表单控件与 `90°` 粗糙手绘 SVG：
   ```text
   <python> scripts/audit_ui_code.py <目标文件或目录> --strict --json
   ```
   检出任何 `error` 或 `warning` 时必须全部修复并复跑至 `passed: true`（零错误、零警告）后才允许交付。
2. **双视口视觉闭环（支持优雅降级）**：
   - 若宿主具备本地预览与浏览器截图能力：在目标逻辑视口（桌面端 `1440×900`、移动端 `375×812`）实际渲染截图，对照 [总监调音与走查](references/steering-and-audit.md) 检查文字重叠、横向溢出、触控热区与视觉重心，修正偏差后交付。
   - 若宿主无浏览器渲染能力：如实说明已完成静态代码审计、未执行实时画面截图，并附带针对本次界面的 3～5 条关键人工视觉核验点，严禁伪造“已截图验证”结论。

## 交付与阶段延伸规范

交付时保持简明：列出创建/修改的文件路径、基于该业务做出的视觉方向与材质取舍、静态审计结果及已验证/未验证的视口范围。阶段性交付末尾可提供不超过 3 条贴合当前状态的下一步延伸选项（第一条标“推荐”，写明预期收益与大致代价），由用户按需选择。
