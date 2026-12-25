# 黄金结构骨架、业务视觉主角与矢量图标基准（告别传统 OA 线框感）

> 上级入口：[SKILL.md](../SKILL.md)（在 `build` 新建构建与 `reconstruct` 重构桌面/工作台界面时必读本文件，用于消除“深蓝左栏 + 营销大口号页头 + 干瘪三行文字表 + 虚线预览空框”的廉价后台平均感）

## 目录

- [1. 为什么常规生成结果和一线商业案例有代差（四大硬约束）](#1-为什么常规生成结果和一线商业案例有代差四大硬约束)
- [2. 骨架 A：外框退让画布 + 纯白悬浮主工作岛 + 48px 单行顶栏](#2-骨架-a外框退让画布--纯白悬浮主工作岛--48px-单行顶栏)
- [3. 骨架 B：文档/排版/生成类的“实时微缩 A4 纸张对照台”主角](#3-骨架-b文档排版生成类的实时微缩-a4-纸张对照台主角)
- [4. 骨架 C：证照/标书/合同审查类的“原件高亮锚点切片 ↔ 字段核对”主角](#4-骨架-c证照标书合同审查类的原件高亮锚点切片--字段核对主角)
- [5. 标准 1.5px 纯净内联 SVG 矢量图标速查基线](#5-标准-15px-纯净内联-svg-矢量图标速查基线)

---

## 1. 为什么常规生成结果和一线商业案例有代差（四大硬约束）

实战评测表明，即便配色合规，只要犯下以下 4 条偷懒习惯，界面就会瞬间退化回 2020 年传统政务 OA 后台，必须在编码前 100% 根除：

1. **桌面工具严禁写“网页营销大口号页头 + 套娃统计框”**：
   - **反例（严禁）**：在桌面软件顶部花 `320px` 高度写 `MATERIAL LIBRARY / 资料管理` → `让每一份资料，都有据可查` 大标语，再套一层灰蓝大框包三张空白统计大卡片，把真正干活的工作区挤到下半屏。
   - **正道**：桌面工作台采用 **外框退让浅灰底座（`padding: 8px`）包裹圆角纯白悬浮主工作岛**；工作岛顶部锁定 **`48px` 单行紧凑命令栏（`.atelier-compact-bar`：视图标题 + 内联筛选胶囊 + `Ctrl K` 搜索槽 + 唯一主动作同行收拢）**，需要宏观数字时紧贴其下放一条 **`1px` 细线拼合通栏指标带（`.atelier-metric-strip`）**，首屏 85% 面积直接留给核心业务画布！
2. **严禁“只有干瘪文字列表，没有业务视觉主角（Domain Visual Protagonist）”**：
   - 一线案例之所以抓人，是因为屏幕核心区一定把**核心业务对象直接具象化**，绝不只摆 3 行文件名留半屏白板，更严禁画一个虚线空框写 `DOCUMENT PREVIEW 原件预览区域`（已被 `audit_ui_code.py` 列为 `error` 拦截）！
   - **必配映射**：
     - **文档排版 / 模板 / 导出工具** → 必配**实时微缩 A4 纸张版式舞台（`.atelier-paper-stage` + `.atelier-a4-sheet`）**，随用户切换“单位通知格式 / 会议纪要格式”实时动态改变纸张上的红头横线、字阶缩进与页码！
     - **标书核验 / 合同审查 / AI 提取工具** → 必配**仿真单据/证照高亮锚点画布（`.atelier-evidence-canvas` + `.atelier-ocr-bbox`）**，左侧在仿真证照页上框出识别字段与置信度角标，右侧一一对应结构化字段核对！
     - **资料库 / 项目协作后台** → 至少填充 **6–8 条状态丰富、含真实辅助元数据的饱满行**，搭配内联分类占比微条与选中行后从底部浮出的深色悬浮批量操作坞（`.atelier-bulk-bar`）。
3. **禁用发旧的高彩度政务深蓝通天侧栏**：
   - 除非品牌明确指定深蓝导航，桌面效率工具优先采用**与外框画布同色系的浅灰退让侧栏（`#F3F4F8`，无右边框，靠右侧纯白圆角主岛自然分界）**或纯净石墨暗色，彻底告别 `#192943` 老式灰蓝迷雾感。
4. **严禁用 `▦ ◇ ▤ ▧ ▱ ◷ ⌕ ⌄` 伪字符冒充图标，严禁挂 `01/02/03` 导航尾号与英文斜杠眉标**：
   - 所有功能与导航图标必须使用统一 `1.5px–1.75px` 描边的 `<svg>`；严禁在导航项末尾硬塞 `01 / 02 / 03` 装饰序号或给每个区块强加 `SECTION / 01` 全大写英文眉标（均已被 `audit_ui_code.py` 硬拦截）。

---

## 2. 骨架 A：外框退让画布 + 纯白悬浮主工作岛 + 48px 单行顶栏

桌面生产力客户端与现代 SaaS 工作台的标准黄金外骨骼（可直接基于此拓扑扩展业务区）：

```html
<div class="atelier-framed-shell" style="display:grid;grid-template-columns:216px minmax(0,1fr);min-height:100dvh;">
  <!-- 左侧退让导航区：直接坐落在浅灰画布上，无生硬右边框，无 01/02 装饰尾号 -->
  <aside style="display:flex;flex-direction:column;justify-content:space-between;padding:8px;">
    <nav aria-label="工作空间导航" style="display:flex;flex-direction:column;gap:4px;">
      <!-- 使用 1.5px 纯净内联 SVG 图标 + 真实待办计数胶囊 -->
      <button type="button" class="atelier-interactive" style="display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:8px;border:0;background:#ffffff;font-weight:600;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z"/></svg>
        <span>企业资料库</span>
        <span class="atelier-numeric" style="margin-left:auto;font-size:11px;color:var(--text-muted);">24</span>
      </button>
    </nav>
  </aside>

  <!-- 右侧唯一悬浮纯白主工作岛 -->
  <main class="atelier-island" style="display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--border-subtle);">
    <!-- 48px 单行紧凑命令顶栏（取代臃肿营销口号大页头） -->
    <header class="atelier-compact-bar">
      <div style="display:flex;align-items:center;gap:12px;">
        <h1 style="font-size:14px;font-weight:600;margin:0;">企业资料库</h1>
        <!-- 同行内联视图/状态筛选胶囊 -->
      </div>
      <div style="display:flex;align-items:center;gap:8px;">
        <span class="atelier-kbd">Ctrl K</span>
        <button type="button" class="atelier-interactive" style="height:32px;padding:0 12px;border-radius:8px;border:0;background:var(--accent-primary);color:var(--accent-foreground);font-size:12px;font-weight:600;">收录新资料</button>
      </div>
    </header>

    <!-- 1px 细线一体式指标带（取代灰框套三张大白卡） -->
    <section class="atelier-metric-strip" aria-label="资料状态概览">
      <div class="atelier-metric-cell"><span style="font-size:12px;color:var(--text-secondary);">有效在库证照</span><strong class="atelier-numeric" style="font-size:18px;">18</strong></div>
      <div class="atelier-metric-cell"><span style="font-size:12px;color:var(--text-secondary);">30 天内临期预警</span><strong class="atelier-numeric" style="font-size:18px;color:var(--warning);">03</strong></div>
      <div class="atelier-metric-cell"><span style="font-size:12px;color:var(--text-secondary);">待人工核验依据</span><strong class="atelier-numeric" style="font-size:18px;color:var(--accent-primary);">02</strong></div>
    </section>

    <!-- 下方核心双栏工作区：左列表 + 右原位业务视觉主角 -->
  </main>
</div>
```

---

## 3. 骨架 B：文档/排版/生成类的“实时微缩 A4 纸张对照台”主角

凡处理文档排版、公文套红、PDF 转换、打印或模板库的界面，必须在主视野右侧或中央放置**随参数实时联动的微缩纸张舞台（`.atelier-paper-stage`）**，让用户直观看到“选不同排版规范时纸面红头、标题字号、行距和页码如何变化”：

```html
<section class="atelier-paper-stage" aria-label="实时版式纸张预览">
  <div class="atelier-a4-sheet">
    <!-- 顶部公文版头/页眉仿真线，随所选排版格式动态切换颜色与显隐 -->
    <div style="border-bottom:1.5px solid #be123c;padding-bottom:8px;margin-bottom:12px;text-align:center;">
      <div style="font-size:11px;font-weight:700;color:#be123c;letter-spacing:0.08em;">标准单位通知版式预览</div>
    </div>
    <!-- 标题与正文微缩层次条 + 真实首段中文示例 -->
    <div style="font-size:13px;font-weight:600;text-align:center;margin-bottom:10px;">关于召开年度工作会议的通知</div>
    <p style="font-size:11px;line-height:1.75;color:#334155;margin:0;text-indent:2em;">
      各部门、各下属单位：现定于本周五下午召开年度总结与标书规范评审会议，原件自动保留备份……
    </p>
    <div class="atelier-numeric" style="margin-top:16px;padding-top:8px;border-top:1px solid #eef0f4;display:flex;justify-content:space-between;font-size:10px;color:#7e8596;">
      <span>行距 28pt · 首行缩进 2 字符</span>
      <span>第 1 / 4 页</span>
    </div>
  </div>
</section>
```

---

## 4. 骨架 C：证照/标书/合同审查类的“原件高亮锚点切片 ↔ 字段核对”主角

凡涉及 AI 文档识别、证照归档核对、标书合规审查或发票对账的界面，**严禁画虚线空框写“原件预览区”**，必须绘制一张带有**高亮识别定位框（`.atelier-ocr-bbox`）的仿真单据/证照画布**，并与右侧结构化核对项双向高亮联动：

```html
<section class="atelier-evidence-canvas" aria-label="证照原件识别依据定位">
  <div style="background:#ffffff;border:1px solid var(--border-subtle);border-radius:8px;padding:16px;display:flex;flex-direction:column;gap:12px;">
    <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #eef0f4;padding-bottom:8px;">
      <strong style="font-size:13px;">食品经营许可证（正本仿真切片）</strong>
      <span class="atelier-numeric" style="font-size:11px;color:var(--text-muted);">第 1 页 · 识别置信度 98%</span>
    </div>
    <!-- 高亮框出 AI 提取依据所在位置 -->
    <div class="atelier-ocr-bbox">
      <div style="font-size:11px;color:var(--accent-primary);font-weight:600;">[依据锚点 A] 证照有效期字段</div>
      <div class="atelier-numeric" style="font-size:13px;font-weight:600;margin-top:2px;">有效期至：2027 年 03 月 18 日</div>
    </div>
  </div>
</section>
```

---

## 5. 标准 `1.5px` 纯净内联 SVG 矢量图标速查基线

无外部图标包（纯静态 HTML/JS 原型）时，统一使用 `width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"` 绘制精致矢量图标：

- **文件夹 / 资料库**：`<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z"/>`
- **文档 / 排版**：`<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>`
- **搜索框前缀**：`<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>`
- **AI 依据核验 / 盾牌勾选**：`<path d="M12 3l7 3v6c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9V6l7-3z"/><path d="m9 12 2 2 4-4"/>`
- **批量打印**：`<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7" rx="1"/>`
- **历史归档盒**：`<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v11a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8M10 12h4"/>`
