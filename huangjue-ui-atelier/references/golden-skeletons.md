# 黄金现代 Bento 骨架、空间节奏与正式上线视图契约（v2.1.0 全项目通用）

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建与 `reconstruct` 重构全场景桌面、移动与 Web 产品时必读本文件，彻底根除“旧原型换皮克隆、左右两大白框通顶一刀切、满屏 1px 灰线框套框、原生粗灰滚动条、负边距压字、裸字母 `? / W` 冒充图标、原生 `<select>` 以及自证免责小广告”的低质感通病）

## 目录

- [1. 全项目通用五大铁律（正式视图、破旧立新防克隆与多卡 Bento 节奏）](#1-全项目通用五大铁律正式视图破旧立新防克隆与多卡-bento-节奏)
- [2. 旗舰骨架 A：数据与多模块协同产品的 5 块式不对称无框 Bento 拓扑](#2-旗舰骨架-a数据与多模块协同产品的-5-块式不对称无框-bento-拓扑)
- [3. 旗舰骨架 B：非仪表盘生产力与创作工具的 5 块式微观丰富度 Bento 拓扑](#3-旗舰骨架-b非仪表盘生产力与创作工具的-5-块式微观丰富度-bento-拓扑)
- [4. 跨项目高精微组件规范（纯白图标底托、属性微浮标、细滚动条与 1.6px SVG）](#4-跨项目高精微组件规范纯白图标底托属性微浮标细滚动条与-16px-svg)

---

## 1. 全项目通用五大铁律（正式视图、破旧立新防克隆与多卡 Bento 节奏）

无论开发企业 SaaS、AI 效率软件、音视频/设计工作坊、电商应用还是跨端业务系统，编码前必须 100% 遵守以下五条通用铁律（均由 `scripts/audit_ui_code.py --strict` 硬拦截）：

1. **铁律一：正式上线生产视图契约 & 破旧立新防克隆（Anti-Sibling-Cloning）**
   - **正式视图与边界隔离**：无论请求称为“软件界面”还是“交互原型”，交付物**就是最终给真实用户使用的生产级视图层**。若项目开发宪章要求说明模拟/环境边界，**只能写入 `README.md` 或 `使用说明.md` 文档，严禁以任何同义句式写进 UI 像素**（如 `设计评审版 / 交互体验：/ 交互练习：/ 演练内容 / 不会生成文件 / 版式示意 / TEST-001`）。
   - **严禁克隆历史旧原型换皮**：在破旧立新（Clean-Slate）新建独立界面或重新设计时，**严禁读取、复制同仓库内旧版原型目录（`prototype* / demo* / 历史原型`）的 DOM/CSS/JS 骨架改个颜色交差**，只准依据需求文档从零设计信息架构，并真实消费导出的 `tokens.css` 语义变量（`token.unused-export` 硬拦截）。
2. **铁律二：多卡错落 Bento 空间节奏（严禁“左右两大白框通顶平分”一刀切！）**
   - **为什么很多重构界面换了配色依然呆板**：因为把主视口粗暴切成了 `grid-template-columns: 1fr 1.2fr; height: 100%` 的**左一个高 `800px` 巨型白框 + 右一个高 `800px` 巨型白框**！“交互流程一步到位”是指少弹窗、少必填项，绝不是把整屏糊成两块无变化的通顶大白板。
   - **全行业通用 Bento 拆分法则**（瑞士单功能极简页、沉浸阅读/播放态与小尺寸硬件 HUD 按各自蓝图豁免）：常规桌面与平板工作台必须按信息权重拆分为 **4～6 个面积有主次、呼吸有疏密的无框 Bento 模块**——例如将单调左栏拆为**“上方：核心配置/状态精要卡 + 微染快捷动作磁贴组”**与**“下方：多维异构信号集合卡”**；将单调右栏拆为**“上方：纯净主视觉舞台卡”**与**“下方：独立分离的 `#161920` 深炭重心行动卡（`.atelier-contrast-anchor`）”**。
3. **铁律三：去边框化大圆角空气感与悬浮胶囊导航**
   - 在明度 `97%` 的清透微雾大底板（`var(--bg-canvas)`）上，主模块采用 **`border: 0` 无边框 + `24px` 大圆角 + 漫射浅柔影（`.atelier-airy-card`）+ `16px–20px` 间距**，卡片内嵌 `#F6F7F9` 无框软托盘（`.atelier-soft-tray`）；
   - 导航优先采用**左侧独立悬浮 `60px` 窄胶囊图标轨（`.atelier-pill-rail`，完整覆盖核心业务与底部设置/帮助）**或**顶部居中悬浮胶囊页签（`.atelier-floating-tabs`）**，一级页面**严禁左上角拼 `工作空间 /` 假面包屑**。
4. **铁律四：器物级图标容器细节（拒绝裸字母 `W / ? / x` 与裸细线图标）**
   - **严禁裸文本字符充当品牌/功能图标（`anti-slop.raw-text-chrome-icon` 拦截）**：禁止在圆圈里写个裸字母 `W / A` 当品牌 Logo，也禁止在按钮里直接塞文本 `? / x / ×` 当帮助或关闭图标，一律使用 `1.5px–1.75px` 纯净矢量 `<svg>`；
   - **彩色动作磁贴必配纯白圆角图标底托（`.atelier-icon-well`）**：`.atelier-pastel-tile` 左上角必须用 `36×36px` 纯白圆角底托托起线性 `<svg>` 图标，并在磁贴右上角配微斜向引导角标（`↗`），彻底告别干瘪裸线框。
5. **铁律五：跨平台工程精致度护栏（细滚动条、防负边距压字、零原生 `<select>`）**
   - **消除 Windows 粗灰原生滚动条（`craft.unstyled-native-scrollbar` 拦截）**：一切 `overflow: auto / scroll` 内部滚动容器必须挂载 `.atelier-thin-scroll`（`6px` 半透明胶囊细滑块）；
   - **严禁负向顶边距叠压遮挡（`craft.negative-margin-overlap` 拦截）**：画布/预览工具条必须置于独立 Flex/Grid 轨道或预留安全内边距，严禁用 `margin-top: -32px` 把工具条硬顶到正文文字上；
   - **全面禁用裸 `<select>` 与 `.paper-line` 假灰条**：下拉框统一使用自定义圆角弹出菜单（`.atelier-pill-select`）。

---

## 2. 旗舰骨架 A：数据与多模块协同产品的 5 块式不对称无框 Bento 拓扑

适用于资产管理、SaaS 协同中台、CRM、项目排期与综合商业套件（以 5 个面积错落的 Bento 模块建立清晰视觉韵律）：

```html
<div class="atelier-airy-canvas" style="min-height:100dvh;display:grid;grid-template-columns:60px minmax(0,1fr);gap:20px;">
  <!-- 独立悬浮 60px 胶囊导航轨：顶部 SVG 品牌徽标 + 中段完整核心视图 + 底部设置与帮助 SVG -->
  <aside class="atelier-pill-rail" aria-label="主导航轨">
    <!-- 顶部品牌 SVG 徽标 + 44x44px 圆形 SVG 导航按钮组 + margin-top:auto 底部设置/帮助 SVG -->
  </aside>

  <div style="display:flex;flex-direction:column;gap:16px;min-width:0;">
    <!-- 顶部通透栏：左产品主标题 + 中央悬浮胶囊分段坞 + 右侧任务计数胶囊与主行动 CTA -->
    <header style="display:flex;align-items:center;justify-content:space-between;gap:16px;">
      <strong style="font-size:18px;">工作台名称</strong>
      <nav class="atelier-floating-tabs" aria-label="视图切换"><!-- 胶囊页签 --></nav>
      <button type="button" class="atelier-lime-cta atelier-interactive">+ 新建项目</button>
    </header>

    <!-- 5 块式错落 Bento 矩阵（拒绝左右两大长方框一刀切！） -->
    <main style="display:grid;grid-template-columns:1.45fr 1fr;gap:20px;align-items:start;">
      <!-- 左纵列（上下拆分为 2 组错落模块）：顶部 34px 核心指标 + 微染磁贴组 / 下方细滚动集合卡 -->
      <div style="display:flex;flex-direction:column;gap:16px;min-width:0;">
        <section class="atelier-airy-card"><!-- Block 1: 核心状态指标 + 90% 灰雾陪衬单柱聚光图 --></section>
        <section class="atelier-airy-card">
          <div class="atelier-thin-scroll" style="max-height:420px;overflow-y:auto;"><!-- Block 2: 异构条目流 --></div>
        </section>
      </div>

      <!-- 右纵列（上下拆分为 2 张独立卡片）：上方深炭重心焦点卡 + 下方 2x2 软托盘洞察详情卡 -->
      <aside style="display:flex;flex-direction:column;gap:16px;min-width:0;">
        <section class="atelier-contrast-anchor"><!-- Block 3: #161920 深炭焦点卡 + 亮柠胶囊行动 --></section>
        <section class="atelier-airy-card"><!-- Block 4: 选中对象 2x2 .atelier-soft-tray 属性矩阵 --></section>
      </aside>
    </main>
  </div>
</div>
```

---

## 3. 旗舰骨架 B：非仪表盘生产力与创作工具的 5 块式微观丰富度 Bento 拓扑

适用于批处理工具、媒体/设计工作坊、AI 编辑器与本地桌面效率软件（**即使业务不需要虚构 KPI 折线图，也绝不退化成“左列表 + 右白板”两块死板长方形**）：

1. **左中上 — 核心配置精要卡 + 微染快捷动作磁贴组（Blocks 1 & 2）**：
   - **配置精要卡**：直接用 3 枚并排 `.atelier-soft-tray` 微参数槽可视化展示当前生效的规则/预设核心属性（如输出规格、引擎模式、自动化策略）及一键切换/新建入口，拒绝把核心配置缩成角落一个小胶囊；
   - **微染动作磁贴组（2–3 格 `.atelier-pastel-tile`）**：采用高明度薄荷（`#E3F7ED / #123829`）、冰蓝（`#E6F0FE / #193B7A`）、暖杏（`#FDF0E1 / #6E3B10`），每格标配 **左上 `.atelier-icon-well` 纯白圆角图标底托 + 右上 `↗` 引导角标 + 清晰主副标题**。
2. **左中下 — 多维异构信号队列卡（Block 3，挂载 `.atelier-thin-scroll`）**：
   - 即使队列处理的是同类对象，每一行也必须呈现真实的**多维业务信号差异**：左侧类型色标（`.atelier-filetype-badge`）+ 中部标题与来源分组 + 右侧等宽体量数值（如页数/时长/大小 `tabular-nums`）与差异化预检状态胶囊（如暖杏色特殊结构提醒、翠绿就绪圆点），彻底打破 8 行复制粘贴的复读机感。
3. **右上 — 带独立控制轨与 `.atelier-inspector-chip` 属性浮标的主视觉舞台卡（Block 4）**：
   - 舞台顶部或底部设立**独立不挡字的 `.atelier-canvas-toolbar` 控制轨**（前后对比分段器、缩放比例、分页/帧步进，**严禁用负 `margin-top` 压住舞台正文**）；舞台内对象侧边点缀 1–2 枚 `.atelier-inspector-chip` 实时属性微浮标（直观体现专业工具的识别/渲染深度）。
4. **右下 — 独立分离的 `#161920` 深炭输出与一键执行焦点卡（Block 5，`.atelier-contrast-anchor`）**：
   - 从白色舞台卡中**物理拆分出来**作为右下独立 Bento 卡片：左侧清晰罗列输出目标路径、生效范围计数与预检摘要，右侧放置唯一醒目的 `#A3F53B` 亮柠（或品牌高对比）胶囊主按钮，稳住全屏视觉重心。

---

## 4. 跨项目高精微组件规范（纯白图标底托、属性微浮标、细滚动条与 1.6px SVG）

1. **纯白圆角图标底托（`.atelier-icon-well`）与属性微浮标（`.atelier-inspector-chip`）**：
   - 在任何微染色磁贴或软托盘中，用 `<span class="atelier-icon-well"><svg .../></span>` 包裹图标建立精致明度层次；在主预览画布中用 `.atelier-inspector-chip` 展示核心对象的结构化参数。
2. **跨平台纤细滚动条（`.atelier-thin-scroll`）与自定义胶囊下拉（`.atelier-pill-select`）**：
   - 所有内部滚动列表与画布容器一律添加 `atelier-thin-scroll` 类，消除 Windows 默认粗灰滚动条；所有单选选择器采用 `<button type="button" class="atelier-pill-select">` 配无框圆角浮层菜单（零原生 `<select>`）。
3. **纯净 `1.6px` 矢量 `<svg>` 通用图标路径（含品牌几何、帮助、右上角引导箭头）**：
   - 品牌几何徽标：`<path d="M12 3L4 7.5v9L12 21l8-4.5v-9L12 3z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>`
   - 右上引导角标（`↗`）：`<path d="M7 17L17 7M9 7h8v8"/>`
   - 帮助圆圈问号：`<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.8 2.1c-.9.6-1.3 1.1-1.3 2.1M12 17h.01"/>`
   - 设置六角齿轮：`<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.08a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51h.08a1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.08a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>`
