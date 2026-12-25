# 黄金结构骨架、C 位主舞台构图与正式软件真实度铁律（v1.1.0）

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建与 `reconstruct` 重构桌面/工作台界面时必读本文件，用于彻底消除“满屏惨白大表格 + 右侧小邮票预览 + 原型免责小广告 + 左上角无脑假面包屑”的平庸感）

## 目录

- [1. 正式软件真实度与反平庸三大铁律（一票否决）](#1-正式软件真实度与反平庸三大铁律一票否决)
- [2. 范式 I（文档/排版/创作类）：三栏工作坊 · C 位宽幅纸张主舞台构图](#2-范式-i文档排版创作类三栏工作坊--c-位宽幅纸张主舞台构图)
- [3. 范式 II（资料库/标书/SaaS 类）：深色压舱 Bento 概览 + 富图形清单 + 拟真证照台](#3-范式-ii资料库标书saas-类深色压舱-bento-概览--富图形清单--拟真证照台)
- [4. 标准 1.5px 纯净内联 SVG 矢量图标速查基线](#4-标准-15px-纯净内联-svg-矢量图标速查基线)

---

## 1. 正式软件真实度与反平庸三大铁律（一票否决）

实战对比证明，普通原型之所以跟一线 Behance 商业作品有巨大差距，根源不在代码没跑通，而在于犯了以下 3 类致命的“草稿化与白开水化”错误（均已接入 `scripts/audit_ui_code.py --strict` 硬报错拦截）：

1. **铁律一：100% 正式生产软件界面，绝对禁止任何“原型/示例/模拟”免责文案！**
   - **定位**：交付的交互原型是**直接供后续研发 1:1 照着制作的正式软件界面**，绝不是低保真线框说明文档！
   - **硬性封杀（出现即 `error`）**：界面任何角落（侧栏底、顶栏徽标、预览角标、按钮小字、弹窗、数据名）**严禁出现** `原型演示`、`交互原型`、`演示模式`、`演示操作`、`示例数据`、`虚构资料`、`添加示例材料`、`示例批次`、`模拟处理/结果`、`示意·非真实预览`、`仅供界面演示`、`不会读取或修改本机文件`！
   - **正道**：所有按钮、状态与数据全部按真实正式产品撰写（如 `导入文档`、`扫描文件夹`、`开始批量排版`、`本地排版引擎就绪`）。若需向用户说明“静态页面未连接后端”，只能在对话回复或独立文档里说，**半个字都不准写进软件 UI 画面**！
2. **铁律二：严禁左上角无脑塞假面包屑，严禁同屏双标题与双搜索框！**
   - **硬性封杀（出现即 `error`）**：只要当前处于侧栏一级模块页（如“批量排版”“资料管理”），**严禁在顶栏左上角机械拼接 `工作空间 / XXX`、`工作区 / XXX`、`首页 / XXX` 伪面包屑**！面包屑仅限真正钻入 2 层以上深层子目录或具体标段子页时在列表区按需提供返回路径。
   - **零重复原则**：同一视口内，当前模块标题**只准出现 1 次**，搜索框（`Ctrl K`）**只准出现 1 个**——绝不允许顶栏写一遍标题和搜索框，往下 50px 又写一遍大号 `<h1>` 和第二个搜索框！
3. **铁律三：打破“95% 惨白大表格”，执行【C 位主舞台倒置 + 深色压舱锚点 + 图形化微组件】！**
   - **为什么全白界面平庸寡淡**：如果把 75% 屏幕画成白底灰线的大表格，把真正的文档预览挤在右上角做成 `164px` 小邮票，或者在纸面上画几根灰色假横条（`.paper-line` 已硬报错拦截！），再好看的字体也会退化成无聊的电子表格。
   - **视觉丰富度三件套（必配）**：
     1. **主次面积倒置**：编辑/排版/预览类软件必须把 **50%+ 的中央/主右侧黄金面积交给 `400px–460px` 宽幅高仿真纸张主舞台**，文件队列收敛为 `280px–310px` 紧凑高密度卡片轨；
     2. **深色反差压舱卡（`.atelier-dark-anchor`）**：在大面积浅色界面中，引入 **1 张 `#141722` 深曜石高反差状态主卡**（内嵌环形进度仪或核心指标）稳住整屏视觉重心，彻底告别苍白；
     3. **数据图形化替代干瘪纯文字**：用**分段彩色健康度光谱条（`.atelier-spectrum-bar`）**、**剩余效期进度微条**、**双色柔光圆角文档徽章（`.atelier-duotone-icon`）**与**真实红头/红章几何环/排版标尺气泡**取代单调文字行。

---

## 2. 范式 I（文档/排版/创作类）：三栏工作坊 · C 位宽幅纸张主舞台构图

适用于《文档工作台》、公文/标书排版器、PDF 工具、AI 写作与知识工作台。**严禁做成“左大宽表 + 右窄栏小邮票”**，必须采用 **三栏精密工作坊拓扑（`196px 柔雾磨砂导航 : 300px 紧凑批次卡片轨 : Fluid 宽幅双态纸张主舞台`）**：

```html
<div class="atelier-framed-shell" style="display:grid;grid-template-columns:196px 304px minmax(0,1fr);height:100dvh;">
  <!-- 1. 左侧液态磨砂导航栏：零假文案，零 01/02 尾号 -->
  <aside class="atelier-liquid-sidebar" style="display:flex;flex-direction:column;justify-content:space-between;padding:12px;">
    <nav aria-label="主功能导航" style="display:flex;flex-direction:column;gap:4px;">
      <!-- 1.6px 纯净 SVG 图标 + 真实待处理文件计数 -->
    </nav>
    <!-- 底部放真实引擎/配额状态卡，严禁写“原型演示” -->
  </aside>

  <!-- 2. 中栏：304px 紧凑高密度文件队列轨（取代霸占全屏的空旷白表格） -->
  <section class="atelier-island" style="display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--border-subtle);">
    <!-- 顶栏直接放模块标题 + 导入按钮，不加“工作空间 /”假面包屑 -->
    <header class="atelier-compact-bar">
      <h1 style="font-size:14px;font-weight:600;margin:0;">待排版队列 (8)</h1>
      <button type="button" class="atelier-interactive">导入文档</button>
    </header>
    <!-- 紧凑双行文档卡片流：双色柔光图标 + 文件名 + 诊断标签（如“3处字号待统一”） -->
  </section>

  <!-- 3. 右侧主舞台（占 50%+ 宽度）：C 位宽幅高仿真 A4 纸张舞台 + 顶部版式控制带 + 底部深色执行坞 -->
  <main class="atelier-island" style="display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--border-subtle);">
    <header class="atelier-compact-bar">
      <!-- 规范方案胶囊切换（单位红头通知 / 会议纪要 / 商务简报） + 排版前/排版后对照开关 -->
    </header>
    <div class="atelier-paper-stage" style="flex:1;overflow:auto;">
      <!-- 420px+ 宽幅真实排版纸张（.atelier-a4-sheet），含真实红头横线、印章矢量环、完整中文段落与字阶标尺批注气泡 -->
    </div>
  </main>
</div>
```

---

## 3. 范式 II（资料库/标书/SaaS 类）：深色压舱 Bento 概览 + 富图形清单 + 拟真证照台

适用于《标书助手》、企业资质资料库、云盘资产管理、CRM 与审批工作台。**废除苍白无力的 4 等分白底数字格**，用深浅反差 Bento 头部建立高级感：

```html
<!-- 顶部不对称深浅反差 Bento 概览带（拒绝全屏惨白） -->
<section style="display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:12px;padding:16px;">
  <!-- 压舱主卡：#141722 深曜石高反差卡 + SVG 环形齐套率仪表 -->
  <div class="atelier-dark-anchor" style="display:flex;align-items:center;justify-content:space-between;gap:16px;">
    <div>
      <div style="font-size:12px;color:#94a3b8;">当前标段资质齐套率</div>
      <div class="atelier-numeric" style="font-size:26px;font-weight:700;margin-top:4px;">88.5%</div>
      <div style="font-size:11px;color:#34d399;margin-top:4px;">距截标剩余 18 天 · 仅缺 1 项审计附件</div>
    </div>
    <!-- 52x52 SVG 环形进度仪 -->
  </div>

  <!-- 图形化健康度光谱卡：分段彩色光谱条直观呈现有效/临期/过期占比 -->
  <div class="atelier-island" style="padding:16px;border:1px solid var(--border-subtle);display:flex;flex-direction:column;justify-content:space-between;">
    <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--text-secondary);">
      <span>在库证照效期健康度</span>
      <strong class="atelier-numeric" style="color:var(--text-primary);">24 份有效</strong>
    </div>
    <div class="atelier-spectrum-bar">
      <span style="width:76%;background:#16a34a;"></span>
      <span style="width:14%;background:#ea580c;"></span>
      <span style="width:10%;background:#e11d48;"></span>
    </div>
  </div>
</section>
```

- **右侧高拟真证照/单据核验面板要求**：必须渲染真实证照双线内框、红色矢量印章几何环、真实结构化证照字段（企业名称、统一社会信用代码/许可证号、发证机关、有效期限）及可交互高亮的 `.atelier-ocr-bbox` 识别定位框，**严禁使用 `.paper-line` 灰色占位横条或写“虚构资料·仅供演示”**！

---

## 4. 标准 `1.5px` 纯净内联 SVG 矢量图标速查基线

统一使用 `width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"`：

- **文件夹 / 资料库**：`<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z"/>`
- **文档 / 排版**：`<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>`
- **搜索框前缀**：`<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>`
- **资质核验盾牌**：`<path d="M12 3l7 3v6c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9V6l7-3z"/><path d="m9 12 2 2 4-4"/>`
- **批量打印**：`<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7" rx="1"/>`
- **历史归档盒**：`<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v11a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8M10 12h4"/>`
