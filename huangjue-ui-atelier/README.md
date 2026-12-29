# Huangjue UI Atelier（高定全场景 UI/UX 设计技能）

`huangjue-ui-atelier` 是一套面向全场景软件界面、并针对**桌面客户端与移动端应用/小程序**深度强化的高定设计与前端实现技能包。它坚持**“因品制宜，拒绝千篇一律”**，通过前置 `DESIGN.md` 设计契约、八大正交审美预设、按业务语境选配的光学材质与全链路产品架构抽屉、中英混排排版标尺、双端物理交互规约及零依赖静态代码扫描器，帮助智能体既消除廉价“AI 味”，也告别平庸寡淡的扁平线框感。

## 核心能力亮点

- **八大正交审美预设（覆盖桌面、移动、官网、硬件屏幕与复古专题）**：内置 `precision-tool`（克制精密工具与极简高密度后台）、`frosted-airy`（柔和情感玻璃、透明感数据与节奏 Bento）、`tactile-control`（微立体物理触感）、`dense-cockpit`（高密度专业控制台、海事地图调度与三栏决策舱）、`immersive-void`（深色沉浸、内容溶色与电影/电竞舞台）、`editorial-narrative`（报刊级文字密集阅读、画册式静奢电商与数字艺术策展）、`industrial-hud`（工业未来主义与软硬一体设备屏幕 HUD）及 `retro-nostalgic`（80s 复古数字桌面与怀旧系统语言），支持一键导出 CSS 变量、Tailwind 配置、JSON 令牌及 Flutter / React Native 主题常量。
- **开源 UI 组件库与 Icon 光学图标体系智能选型决策（`v2.3.0` 新增）**：在 `references/stack-adapters.md` 与 `scripts/resolve_blueprint.py` 中深度归纳 7 大主流 UI 组件库（`shadcn/ui`、`HeroUI`、`PrimeVue / PrimeReact`、`daisyUI`、`Ant Design`、`MUI / MUI X`）与 12 大开源 Icon 库（`Heroicons`、`Phosphor`、`Lucide`、`Tabler`、`Fluent`、`Font Awesome`、`Remix`、`Simple Icons`、`Ionicons`、`Material Symbols`、`Octicons`、`Iconify`）的光学基因、最佳场景与商业授权红线（如 PrimeUI 新版分级许可核对、Heroicons 316 图标冻结边界、Font Awesome CC BY 4.0 + MIT 注释保留）。
- **桌面恒定视口壳层、无左侧色条纯净选中态、强制光学图标与中轴线像素对齐（`v2.2.0`–`v2.4.0` 旗舰精修）**：内置 `.atelier-desktop-shell`（桌面态刚性锁定 `height: 100dvh; overflow: hidden`，根治切页与增删内容时软件外框忽长忽短、上下跳动）、`.atelier-active-row`（整块均匀微底色选中态，告别圆角行左侧畸变月牙色块竖条）、`.atelier-check` + `.atelier-check-label`（自绘圆角复选框与文字中轴线像素级对齐）、`.atelier-popover-menu` 与 `.atelier-icon-duotone`；通过 `audit_ui_code.py --strict` 机械硬拦截**删光图标退化为纯文字侧轨/单字汉字 `文` Logo（`craft.missing-vector-icons`）**、**选中行左侧 `border-left` / `inset 3px 0` 单侧色块竖条（`craft.left-accent-stripe`）**、**桌面壳未锁高度与 `main { margin: auto }` 垂直漂移（`layout.unlocked-desktop-shell` / `flex-margin-auto-drift`）**、**复选框 `<label>` 文字失齐（`craft.unaligned-check-label`）**、一切原生表单/筛选控件、手搓 `90°` 尖角粗糙 SVG、左上角面包屑/冗余软件名、双重主导航与英文 `.eyebrow` 眉标。
- **确定性蓝图路由与零混搭防歧义引擎（`v0.9.0`–`v1.0.0`）**：内置零依赖 `scripts/resolve_blueprint.py`（Code-as-Router），将 13 类正交业务域与 5 类载体确定性锁定为**唯一预设 + 唯一允许的 CSS 光学模块切片（`Module A–G`）+ 必配业务视觉主角 + 语境豁免白名单 + 最小按需阅读章节**，省去 70% 无关文档读取并彻底杜绝多风格串味。
- **情感化透明感数据、温暖颗粒与清爽金融数字（`v0.8.0` 升级）**：在 `assets/atelier-craft.css` 与 `references/craft-recipes.md` 中沉淀三栏极简文字/AI 浮岛工作台、柔和渐变半透明数据图形与克制阻尼动效、温暖燕麦微颗粒肌理、瑞士国际主义单功能网格、四级金融数字防乱层次（整数小数明度分离）以及“正文退隐、节点出场”的柔和语义角色插画规范。
- **全链路流程与成套多页面同构系统（`v0.8.0` 升级）**：通过 `references/product-flows-and-cohesion.md` 规范“单一任务原子·多视图同构投影”（告别逐页割裂设计）、围绕截止时间与分工的多任务执行流、人性化家庭责任共担流、问诊渐进降维、选座锁位至入场码闭环、画册式静奢混排、博物馆策展双轨导航、多品牌共用 Bento 面积权重及海事“地图·列表·准备度”三向联动。
- **确定性去 AI 味、反伪字符图标与 `--strict` 零警告门禁**：附带零第三方依赖的 Python 标准库扫描工具（完整覆盖 `.html/.css/.js/.tsx/.vue` 等），机械硬拦截 Emoji 与 `▦/▤/⌕` 粗糙 Unicode 伪图标、`SECTION / 01` 英文斜杠眉标与导航 `01/02` 装饰尾号、空洞“原件预览占位框”、非 `4px/8px` 魔法间距、纯黑硬编码与无障碍隐患；支持 `quieter`、`bolder`、`polish`、`compact`、`touch-fit` 五种总监级语义微调。

## 安装与快速开始

你可以通过以下任一方式安装本技能：

1. **交给 AI 智能体自动安装**：直接将本仓库地址发送给你的编码智能体（Agent），让其为你安装 `huangjue-ui-atelier` 技能。
2. **使用命令行一键安装**（推送至 GitHub 仓库后）：
   ```bash
   npx skills add https://github.com/HuangYKai00/huangjue-ui-atelier
   ```
3. **本地目录直接接入**：将 `huangjue-ui-atelier` 文件夹复制或软链接至项目的 `.agents/skills/huangjue-ui-atelier` 目录，或放入你的全局技能目录即可生效。

## 配置说明

**无需额外配置**。本技能开箱即用，不依赖任何付费生图服务、外部环境变量或第三方 API 密钥。

## 使用方式

激活技能后，可直接在对话中按自然语言发起不同阶段的设计与界面开发任务：

- **建立项目设计系统**：“帮我为这款桌面端本地笔记软件初始化 `DESIGN.md` 和主题 CSS 变量，采用克制精密工具风格。”
- **新建桌面或移动界面**：“按当前项目的设计契约，实现移动端订单核销页面，注意单手触控热区、底部安全区以及空数据与骨架加载状态。”
- **总监级调音精修**：“当前这个后台页面卡片框太多太吵了，按降噪克制（quieter）和高密度紧凑（compact）方向优化一版，保留现有全部交互逻辑。”
- **参考截图借鉴或还原**：“参考这张截图的留白比例与字阶层次，重新设计我们自己的数据订阅设置页。”
- **去 AI 味体检**：“扫描 `src/components` 目录下的界面代码，排查残留的 AI 味样式、魔法间距和无障碍隐患。”

### 命令行辅助工具单独调用

你也可以在终端直接运行内置的三个零依赖脚本：

```bash
# 1) 根据业务需求确定性锁定预设、切片提取唯一允许的 CSS 材质模块并输出互斥边界
python huangjue-ui-atelier/scripts/resolve_blueprint.py --query "三栏AI笔记和任务管理桌面软件" --include-css

# 查看全部 13 类正交业务蓝图清单（支持附加 --json）
python huangjue-ui-atelier/scripts/resolve_blueprint.py --list

# 2) 查看八大正交预设清单并导出指定预设令牌（支持 css | tailwind | json | client）
python huangjue-ui-atelier/scripts/export_tokens.py --preset precision-tool --format css --output src/styles/tokens.css

# 3) 对界面目录或文件运行静态去 AI 味与跨端隐患审计
python huangjue-ui-atelier/scripts/audit_ui_code.py src/components --strict
```

## 兼容性与运行环境

- **操作系统**：完整支持 Windows、macOS 与 Linux。
- **宿主兼容**：遵循通用 Agent Skill 标准规范，可在各类支持 `SKILL.md` 的主流 AI 编码智能体与桌面/终端环境中直接加载。
- **脚本依赖**：内置 Python 脚本仅依赖 **Python 3.10 及以上版本的标准库**，无需执行 `pip install`；若运行宿主缺少本地浏览器截图工具，技能会自动优雅降级为静态规则审计与结构化人工走查清单。

## 适用边界与数据隐私

- **适用边界**：专精于软件产品界面视觉体系、端侧交互架构、组件状态与前端/客户端视图层代码质量；**不用于**纯后端接口开发、数据库迁移、构建打包配置、普通海报插画绘制或无界面改动的纯逻辑重构。
- **数据与隐私边界**：所有设计契约生成、令牌导出与源码静态审计均 **100% 在本地文件系统离线完成**，不会向任何外部服务器上传项目源码、设计截图或业务数据，也不会读取、存储或输出任何系统密钥与个人凭据。
