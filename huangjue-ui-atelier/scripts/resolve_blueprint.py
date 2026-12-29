#!/usr/bin/env python3
"""Huangjue UI Atelier 确定性蓝图与互斥材质路由引擎（Code-as-Router, v2.6.0）。

仅依赖 Python 3.10+ 标准库。将业务域（Domain / 自然语言需求描述）与目标端侧载体（Target）
确定性收敛为：
1. 唯一锁定的审美预设（Preset ID）与令牌导出命令；
2. 唯一允许加载的 CSS 光学材质模块（Module A–G），物理阻断多风格混搭串味；
3. 当前语境下的“豁免白名单”与“互斥禁用红线”（消除前后规则歧义）；
4. 端侧物理硬约束与最小按需阅读章节定位（减少 70% 无关参考文档加载）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
CRAFT_CSS_PATH = SKILL_ROOT / "assets" / "atelier-craft.css"

TARGET_ALIASES: dict[str, str] = {
    "desktop": "desktop",
    "pc": "desktop",
    "electron": "desktop",
    "tauri": "desktop",
    "macos": "desktop",
    "windows": "desktop",
    "mobile": "mobile",
    "ios": "mobile",
    "android": "mobile",
    "miniapp": "mobile",
    "wechat": "mobile",
    "app": "mobile",
    "web": "web",
    "responsive-web": "web",
    "landing": "web",
    "site": "web",
    "hybrid": "hybrid",
    "responsive": "hybrid",
    "cross-platform": "hybrid",
    "hardware": "hardware",
    "hardware-screen": "hardware",
    "oled": "hardware",
    "embedded": "hardware",
}

TARGET_CONSTRAINTS: dict[str, dict[str, Any]] = {
    "desktop": {
        "target_id": "desktop",
        "label": "桌面客户端 / 大屏专业工作台",
        "viewport_baseline": "1440x900",
        "min_hit_target": "28x28px（常规按钮高 32px–36px）",
        "body_typography": "正文 13px–14px，行高 1.5–1.6，数字强制 tabular-nums",
        "physical_rules": [
            "【WCAG 2.2 AA 与键盘可达性最高优先】按钮与正文对比度 >= 4.5:1，自定义顶栏预留拖拽区与 no-drag，高频操作配 Cmd/Ctrl+K、Esc 关闭浮层、Tab 焦点闭环与清晰 :focus-visible 焦点环",
            "【桌面恒定视口壳层 & 因品制宜构图】桌面侧轨应用外层使用 .atelier-desktop-shell 锁定 height:100dvh; overflow:hidden（禁四向 margin:auto 垂直漂移）；仅 frosted-airy 工作台选用 4–6 卡等高 Bento，瑞士极简/高密度监控舱/报刊画册各自遵循专属版式，拒绝千篇一律",
            "【导航正交、图标对齐与生产/原型分流】默认 production 模式零元免责横幅（沙盒风险演示可显式启用 --mode prototype）；扁平一级页禁左上假面包屑与重复 .wordmark（3 层以上深目录钻取可正常用路径导航）；侧轨必配矢量图标，复选框 <label> 加 .atelier-check-label，激活行禁左侧月牙色块条",
        ],
        "reference_section": "references/desktop-and-mobile.md#2-桌面端物理交互规约desktop-app--workbench",
    },
    "mobile": {
        "target_id": "mobile",
        "label": "移动应用 / 微信小程序 / 手机 H5",
        "viewport_baseline": "375x812（兼容 320px–390px 零横向溢出）",
        "min_hit_target": "44x44pt / 48x48dp / 88x88rpx（相邻可点间距 >= 8px）",
        "body_typography": "正文 15px–16px（输入框 >= 16px 防自动缩放），中文行高 1.65–1.75",
        "physical_rules": [
            "全屏容器使用 100dvh / SafeArea，严禁硬写 100vh 导致底栏被裁切",
            "彻底零悬停依赖（Zero-Hover）：严禁把任何操作入口藏在 hover 态",
            "主操作下沉至拇指热区并叠加 safe-area-inset-bottom，次级筛选优先用底部半屏抽屉（Bottom Sheet）",
        ],
        "reference_section": "references/desktop-and-mobile.md#3-移动端物理交互规约mobile-app--小程序--h5",
    },
    "web": {
        "target_id": "web",
        "label": "品牌官网 / 响应式 Web 应用",
        "viewport_baseline": "1440x900 桌面与 375x812 移动双视口闭环",
        "min_hit_target": "桌面 >= 32px，移动断点下自动扩容至 >= 44px",
        "body_typography": "标题鲜明字阶反差（中文标题字距 >= -0.01em），正文行宽控制在 22–38 汉字 / 65ch",
        "physical_rules": [
            "悬停反馈包裹在 @media (hover: hover) 中，并兼容 prefers-reduced-motion",
            "移动端断点下多栏/宽表重构为单列流或双行结构化卡片，严禁 375px 下出现水平滚动条",
        ],
        "reference_section": "references/desktop-and-mobile.md#4-双端响应式跨界协同responsive--hybrid",
    },
    "hybrid": {
        "target_id": "hybrid",
        "label": "跨端自适应产品（桌面 + 移动统一设计体系）",
        "viewport_baseline": "1440x900 & 375x812 双视口同步验收",
        "min_hit_target": "桌面紧凑态 >= 32px，触控态 >= 44pt / 48dp",
        "body_typography": "跨端锁定品牌几何基因与字重（最多 3 档），桌面行高 1.55–1.6，移动行高 1.68",
        "physical_rules": [
            "导航拓扑随断点重构（桌面常驻侧栏 -> 平板窄图标轨 -> 手机底部 Tab 栏/半屏抽屉）",
            "跨端共享同一套语义色彩令牌与原子状态胶囊，禁止桌面直角硬朗风到手机突变为卡通风",
        ],
        "reference_section": "references/desktop-and-mobile.md#4-双端响应式跨界协同responsive--hybrid",
    },
    "hardware": {
        "target_id": "hardware",
        "label": "AI 智能硬件内嵌屏幕 / 车载穿戴触控 HUD",
        "viewport_baseline": "按物理屏幕比例（方屏/圆屏安全内接区）锁定无滚动单屏",
        "min_hit_target": "52x52px 以上大模块盲操热区",
        "body_typography": "核心遥测参数、频率、电量与时间全面启用等宽技术字体 tabular-nums",
        "physical_rules": [
            "采用 #050608 深曜石底实现 OLED 无界融边，消除“屏幕内套网页框”割裂感",
            "单指盲操瞬时反馈，禁止多层深菜单与细小关闭叉号",
        ],
        "reference_section": "references/product-flows-and-cohesion.md#3-工业未来主义与软硬一体嵌入式屏幕-hud-规范",
    },
}

PRESET_TO_DEFAULT_MODULE: dict[str, str] = {
    "precision-tool": "Module A",
    "frosted-airy": "Module B",
    "tactile-control": "Module C",
    "dense-cockpit": "Module A",
    "immersive-void": "Module D",
    "editorial-narrative": "Module E",
    "industrial-hud": "Module F",
    "retro-nostalgic": "Module G",
}

ALL_MODULES: dict[str, str] = {
    "Module A": "精密顶光薄边、三栏浮岛工作台、瑞士理性细线与金融角分降噪",
    "Module B": "柔和情感玻璃、低饱和弥散底、半透明渐变数据柱、节奏 Bento 与温暖燕麦微颗粒",
    "Module C": "软雕塑微立体物理按键与刻度触控",
    "Module D": "深空静默暗底、克制暗紫微光与浅色空间悬浮 HUD",
    "Module E": "内容主色动态聚光舞台、封面溶色暗玻璃与先锋巨字取景器网格",
    "Module F": "工业未来主义与嵌入式硬件 OLED 无界准星 HUD",
    "Module G": "80s 复古米灰横纹窗口、零模糊硬像素投影与琥珀 CRT",
}

BLUEPRINTS: dict[str, dict[str, Any]] = {
    "ai-notes-workbench": {
        "id": "ai-notes-workbench",
        "title": "现代无框空气感创作工作坊、批处理与 AI 效率空间",
        "default_target": "desktop",
        "preset": "frosted-airy",
        "css_module": "Module B",
        "primary_classes": [".atelier-airy-canvas", ".atelier-desktop-shell", ".atelier-bento-columns", ".atelier-pill-rail", ".atelier-floating-tabs", ".atelier-airy-card", ".atelier-soft-tray", ".atelier-active-row", ".atelier-pastel-tile", ".atelier-icon-well", ".atelier-icon-duotone", ".atelier-card-preview", ".atelier-popover-menu", ".atelier-check", ".atelier-check-label", ".atelier-filetype-badge", ".atelier-canvas-toolbar", ".atelier-inspector-chip", ".atelier-contrast-anchor", ".atelier-balanced-title", ".atelier-thin-scroll", ".atelier-lime-cta", ".atelier-pill-select"],
        "domain_protagonist": "【正交单轨导航 + 双列底边齐平 5 块 Bento】60px 悬浮胶囊轨（绝不与顶栏重复同一级路由！）+ 左列（3 槽配置精要卡 + 不重复动作的 .atelier-pastel-tile + flex:1 整行可激活的多维语义色队列）+ 右列（flex:1 随对象类型动态切换且配真实交互工具条的主舞台卡 + 与左列底边齐平的 #161920 深炭重心行动卡）；次级网格页卡片标配 .atelier-card-preview 微缩视觉骨架",
        "layout_archetype": "references/golden-skeletons.md §1–§4（正交导航去重 + 双列底边齐平 Bento + 次级页微缩预览守恒）",
        "flow_cohesion": "references/product-flows-and-cohesion.md §2 法则 7（成套页面同构·单一原子多视图投影）",
        "scoped_exemptions": [
            "允许采用 97% 清透微雾底（var(--bg-canvas)）、带纯白圆角图标底托的微染 Bento 动作磁贴（薄荷 #E3F7ED / 冰蓝 #E6F0FE / 暖杏 #FDF0E1 配深墨字）与活力青柠胶囊主按钮（#A3F53B 配 #111418 黑字）",
        ],
        "forbidden_mixes": [
            "严禁左胶囊轨与顶胶囊坞重复渲染同一组一级路由，严禁满屏堆砌全大写英文 .eyebrow 眉标，严禁用 :nth-child 给徽章伪随机刷色，严禁双列底边悬空错位或次级页退化为纯文字空大框",
            "严禁免责文字、旧原型克隆、tokens.css 架空、裸 <select>、裸字母 W/?/x 图标、未美化原生粗滚动条或负 margin-top 叠压遮挡文字",
        ],
        "keywords": ["笔记", "文档", "写作", "排版", "批量打印", "公文", "知识库", "三栏", "编辑器", "notis", "notion", "ai工作台", "markdown", "workspace"],
    },
    "multi-view-productivity": {
        "id": "multi-view-productivity",
        "title": "现代无框 Bento 资产/项目/协同与商业效率套件",
        "default_target": "desktop",
        "preset": "frosted-airy",
        "css_module": "Module B",
        "primary_classes": [".atelier-airy-canvas", ".atelier-desktop-shell", ".atelier-bento-columns", ".atelier-pill-rail", ".atelier-floating-tabs", ".atelier-airy-card", ".atelier-soft-tray", ".atelier-active-row", ".atelier-pastel-tile", ".atelier-icon-well", ".atelier-icon-duotone", ".atelier-card-preview", ".atelier-popover-menu", ".atelier-check", ".atelier-check-label", ".atelier-contrast-anchor", ".atelier-balanced-title", ".atelier-thin-scroll", ".atelier-lime-cta", ".atelier-pill-select"],
        "domain_protagonist": "【正交导航 + 双列底边齐平 5 块 Bento 矩阵】60px 悬浮胶囊轨（与顶栏二级视图严格正交不重复）+ .atelier-bento-columns 等高伸展无框 24px 大圆角 Bento 卡（34px 大字阶指标与单柱聚光图 + 带 .atelier-icon-well 纯白图标托的微染磁贴 + flex:1 异构列表 + 与左列底边齐平的 #161920 深炭重心卡 + 次级网格卡片 .atelier-card-preview 微缩骨架）",
        "layout_archetype": "references/golden-skeletons.md §1–§2 & §4（5 块式不对称无框 Bento 骨架 + 单柱聚光图 + 细滚动条）",
        "flow_cohesion": "references/product-flows-and-cohesion.md §1.5 多任务时限执行流 & §2 法则 5/7（Bento 面积权重 + 成套视图同构）",
        "scoped_exemptions": [
            "允许使用活力荧光青柠（#A3F53B 配黑字）主行动胶囊、高明度薄荷/暖杏/薰衣草微染色块（配深墨字）以及 1 张带微光晕染的深炭焦点卡",
        ],
        "forbidden_mixes": [
            "严禁‘设计评审版/虚构样例/不连接本地文件/TEST-001’等任何免责字样与假编号，严禁裸用原生 <select>，严禁山寨黄框假红章证照画框",
            "严禁满屏 1px 灰色边框表格切格子，严禁左上角机械假面包屑与同屏双搜索框",
        ],
        "keywords": ["项目管理", "任务", "看板", "云盘", "文件管理", "资料库", "标书", "投标", "证照", "合同审查", "收录", "归档", "crm", "saas", "后台", "表格", "审批流", "flows", "orchestr"],
    },
    "swiss-single-utility": {
        "id": "swiss-single-utility",
        "title": "瑞士国际主义单核心功能高信任工具",
        "default_target": "web",
        "preset": "precision-tool",
        "css_module": "Module A",
        "primary_classes": [".atelier-swiss-grid", ".atelier-kbd", ".atelier-interactive"],
        "layout_archetype": "references/craft-recipes.md §4.16 瑞士国际主义单核心功能理性网格",
        "flow_cohesion": "references/design-contract.md §3 组件七态交互闭环矩阵",
        "scoped_exemptions": [
            "允许将圆角收紧至 2px–4px 并使用单一高穿透理性信号色（如瑞士钴蓝 #0047FF）",
        ],
        "forbidden_mixes": [
            "严禁堆砌装饰插画、多色粉彩卡片、毛玻璃眩光或空洞营销楼层，一切围绕唯一核心操作容器",
        ],
        "keywords": ["文件传输", "快传", "汇款", "换算", "签章", "加密", "瑞士", "swiss", "transfer", "单功能", "安全工具"],
    },
    "finance-budget-tracker": {
        "id": "finance-budget-tracker",
        "title": "清爽个人金融、收支记账与多模块资产应用",
        "default_target": "mobile",
        "preset": "precision-tool",
        "css_module": "Module A",
        "primary_classes": [".atelier-island", ".atelier-num-cents", ".atelier-interactive"],
        "layout_archetype": "references/craft-recipes.md §5.3 清爽金融与多数字界面的四级防乱法则",
        "flow_cohesion": "references/product-flows-and-cohesion.md §2 法则 3（超级应用跨模块三大锚定物）",
        "scoped_exemptions": [
            "品牌需要破局时可选用深橄榄绿 #1F2A1C + 荧光黄绿 #D4FF33 专业双色替代同质化科技蓝",
        ],
        "forbidden_mixes": [
            "严禁把收支卡片整张涂满刺眼大红大绿（金额保持深中性墨色，仅用微箭头区分收支，角分位用 .atelier-num-cents 降灰）",
            "严禁同屏出现多个同等字号的大金额互相抢夺视觉焦点",
        ],
        "keywords": ["记账", "预算", "金融", "钱包", "理财", "收支", "账单", "fintech", "paylix", "资产", "交易"],
    },
    "emotional-data-app": {
        "id": "emotional-data-app",
        "title": "柔和情感玻璃、透明感数据洞察与语义角色生活应用",
        "default_target": "mobile",
        "preset": "frosted-airy",
        "css_module": "Module B",
        "primary_classes": [".atelier-soft-aura-canvas", ".atelier-soft-glass-card", ".atelier-glass-bar", ".atelier-persona-badge"],
        "layout_archetype": "references/craft-recipes.md §5.1 情感化柔和玻璃与透明感数据图形 & §5.2 语义化几何角色插画",
        "flow_cohesion": "references/product-flows-and-cohesion.md §1.1 高复杂度问诊/健康评估三段渐进式降维",
        "scoped_exemptions": [
            "【重点豁免】允许使用低饱和暖桃/天青/薄荷多点柔和弥散底（.atelier-soft-aura-canvas）与半透明磨砂渐变数据图形（.atelier-glass-bar）",
            "允许在保证 70% 以上纯净留白的前提下，用多巴胺几何角色插画编码性格或习惯状态",
        ],
        "forbidden_mixes": [
            "严禁滑向高饱和刺眼蓝紫/荧光粉赛博霓虹横幅（#8B5CF6 -> #EC4899 仍属一票否决）",
            "严禁在浅粉彩底上写白字（必须配同色系高对比深墨字 >= 5.5:1），严禁混入冷硬终端细框",
        ],
        "keywords": ["睡眠", "健康", "情绪", "心率", "透明数据", "柔和玻璃", "情感化", "习惯", "多巴胺", "角色插画", "冥想", "医疗问诊"],
    },
    "warm-family-and-reader": {
        "id": "warm-family-and-reader",
        "title": "温暖微颗粒家庭日程助手与沉浸式极简阅读器",
        "default_target": "mobile",
        "preset": "frosted-airy",
        "css_module": "Module B",
        "primary_classes": [".atelier-warm-grain", ".atelier-bento-card", ".atelier-persona-badge"],
        "layout_archetype": "references/craft-recipes.md §5.2 沉浸阅读界面退隐铁律",
        "flow_cohesion": "references/product-flows-and-cohesion.md §1.5 人性化家庭日程与家务共担流",
        "scoped_exemptions": [
            "允许在暖燕麦底（#F7F3EB）叠加极克制纸感微颗粒肌理（.atelier-warm-grain）传递人文亲和力",
        ],
        "forbidden_mixes": [
            "阅读器进入正文态后严禁常驻悬浮花哨工具栏或让角色插画侵入正文区（插画仅在空书架与里程碑节点出场）",
            "家庭协作严禁做成冰冷企业工单考核表",
        ],
        "keywords": ["家庭", "日程", "家务", "育儿", "阅读", "电子书", "读书", "颗粒质感", "温暖", "booki", "niva"],
    },
    "bento-collab-and-spatial": {
        "id": "bento-collab-and-spatial",
        "title": "节奏 Bento 审批台、多品牌共用 Bento 与浅色空间玻璃画布",
        "default_target": "hybrid",
        "preset": "frosted-airy",
        "css_module": "Module B",
        "primary_classes": [".atelier-bento-card", ".atelier-contrast-anchor", ".atelier-frosted-glass", ".atelier-fluorescent-pill"],
        "layout_archetype": "references/craft-recipes.md §4.2 行动优先节奏 Bento & §4.3 通底空间画布 + 浅色玻璃 HUD",
        "flow_cohesion": "references/product-flows-and-cohesion.md §2 法则 5（多品牌共用 Bento 骨架·面积定权重）",
        "scoped_exemptions": [
            "允许在浅色 Bento 中嵌入 1 个 #1E2025 深炭反差模块稳住重心，并用单一荧光青柠胶囊（#B4F535 配黑字）高亮待审批锚点",
            "若包含 3D 模型主视觉（如医疗器官/BIM），仅主对象用 3D，周边卡片必须极简扁平退让",
        ],
        "forbidden_mixes": [
            "严禁所有 Bento 卡片做成一模一样的均等尺寸，必须按 2x2 / 2x1 / 1x1 面积表达信息优先级",
        ],
        "keywords": ["bento", "便当盒", "客服", "待办审批", "多品牌", "bim", "工程图纸", "三维模型", "空间画布"],
    },
    "tactile-device-control": {
        "id": "tactile-device-control",
        "title": "软雕塑微立体智能家居遥控与参数调节器",
        "default_target": "mobile",
        "preset": "tactile-control",
        "css_module": "Module C",
        "primary_classes": [".atelier-tactile-key", ".atelier-interactive"],
        "layout_archetype": "references/craft-recipes.md §4.7 移动端圆弧刻度中控台",
        "flow_cohesion": "references/desktop-and-mobile.md §3 移动端物理交互规约",
        "scoped_exemptions": [
            "允许使用 145deg 微体积光与 <=11% 冷调双向空气柔影塑造实体按键按压微缩感（scale(0.96)）",
        ],
        "forbidden_mixes": [
            "严禁做成厚重油腻的老式重阴影拟物风，严禁把微立体按键用于多列数据大表或长文阅读页",
        ],
        "keywords": ["遥控", "智能家居", "iot", "空调", "灯光", "调音", "均衡器", "计算器", "旋钮", "相机参数"],
    },
    "fleet-and-ops-cockpit": {
        "id": "fleet-and-ops-cockpit",
        "title": "海事/物流全域地图调度台与三栏高密度监控决策舱",
        "default_target": "desktop",
        "preset": "dense-cockpit",
        "css_module": "Module A",
        "primary_classes": [".atelier-island", ".atelier-kbd", ".atelier-interactive"],
        "layout_archetype": "references/craft-recipes.md §4.5 左-中-右三栏指挥舱 & §4.13 海事/物流地图·列表·准备度协同台",
        "flow_cohesion": "references/product-flows-and-cohesion.md §2 法则 6（地图·实体列表·准备度三向联动）",
        "scoped_exemptions": [
            "地图底座强制采用低饱和深海/暗岩色，仅将亮青、琥珀、珊瑚红留给航迹信标与异常告警",
        ],
        "forbidden_mixes": [
            "严禁大圆角大留白与装饰性毛玻璃投影浪费宝贵监控面积（圆角收敛至 4px–8px，用 1px 分割线最大化信息吞吐）",
        ],
        "keywords": ["海事", "船队", "物流调度", "地图监控", "指挥舱", "能源", "电力", "运维终端", "交易终端", "oceanix", "gis"],
    },
    "immersive-stage-and-booking": {
        "id": "immersive-stage-and-booking",
        "title": "深空微光 AI/电竞预订流、拍品动态聚光舞台与封面溶色媒体",
        "default_target": "mobile",
        "preset": "immersive-void",
        "css_module": "Module D",
        "primary_classes": [".atelier-immersive-void", ".atelier-chameleon-stage", ".atelier-media-glass"],
        "layout_archetype": "references/craft-recipes.md §4.6 深色沉浸任务流 / §4.8 电影级单品聚光舞台 / §4.11 封面溶色一体界面",
        "flow_cohesion": "references/product-flows-and-cohesion.md §1.2 实时选位->锁位倒计时->支付->动态入场凭证完整状态机",
        "scoped_exemptions": [
            "允许在 85% 深空暗底（#09080E）上围绕单一焦点点缀 12%–20% 克制暗紫微光，或提取拍品/专辑封面主色驱动舞台径向背光（--content-aura）",
        ],
        "forbidden_mixes": [
            "严禁使用死黑 #000000 背景，严禁让背景光效糊掉前景任务勾选、选座状态或核销二维码的锐利对比度",
        ],
        "keywords": ["音乐", "播放器", "播客", "拍卖", "藏品", "电竞", "选座", "订场", "游戏", "暗黑沉浸"],
    },
    "editorial-commerce-and-media": {
        "id": "editorial-commerce-and-media",
        "title": "报刊强排版深度媒体、画册式静奢电商、多频道双气质与数字策展",
        "default_target": "web",
        "preset": "editorial-narrative",
        "css_module": "Module E",
        "primary_classes": [".atelier-display-giant", ".atelier-viewfinder-cell"],
        "layout_archetype": "references/craft-recipes.md §4.9 自然暖调摄影企业站 / §4.10 巨字先锋网格 / §4.12 报刊级文字密集网格",
        "flow_cohesion": "references/product-flows-and-cohesion.md §1.3 画册式静奢电商流 / §1.4 博物馆策展双轨导航 / §2 法则 1&2（双气质同骨架 & 黑白跨端守恒）",
        "scoped_exemptions": [
            "展示大标题允许启用高对比衬线体（中文配思源宋体/宋刻体）或先锋粗体巨字（英文可紧字距 -0.04em，中文标题字距不低于 -0.01em）",
            "暗色阅读态切换为护眼暖炭纸墨底（#121110 / #141311）配柔和米白字",
        ],
        "forbidden_mixes": [
            "静奢电商与博物馆策展严禁塞入闪烁促销红签、倒计时弹窗与死板 1-2-3 分页器",
            "文字密集报刊界面严禁给每段新闻套沉重圆角阴影灰卡片（统一改用 1px 报刊墨线分栏）",
        ],
        "keywords": ["新闻", "报刊", "杂志", "媒体", "电商", "轻奢", "静奢", "画册", "博物馆", "展览", "策展", "地产", "品牌官网", "官网", "产品展示", "品牌展示", "作品集", "复古编辑", "landing page", "showcase"],
    },
    "hardware-oled-hud": {
        "id": "hardware-oled-hud",
        "title": "工业未来主义与 AI 智能硬件内嵌 OLED 屏幕 HUD",
        "default_target": "hardware",
        "preset": "industrial-hud",
        "css_module": "Module F",
        "primary_classes": [".atelier-oled-hud", ".atelier-hud-reticle"],
        "layout_archetype": "references/product-flows-and-cohesion.md §3 工业未来主义与软硬一体嵌入式屏幕 HUD 规范",
        "flow_cohesion": "references/product-flows-and-cohesion.md §3.1–3.3 无界融边、工业安全橙呼应与 >=52px 盲操方块",
        "scoped_exemptions": [
            "允许采用 #050608 近黑底与硬件黑玻璃面板无界融合，配四角精密准星刻度与单一工业安全橙（#FF5500）或仪器荧光青（#00E5FF）",
        ],
        "forbidden_mixes": [
            "严禁出现传统网页顶栏菜单、细碎小按钮或粉彩圆润卡片",
        ],
        "keywords": ["智能硬件", "设备屏幕", "圆屏", "方屏", "hud", "车载", "手表", "穿戴", "机器人", "工业未来", "oled"],
    },
    "retro-80s-desktop": {
        "id": "retro-80s-desktop",
        "title": "80s 复古数字桌面重构与琥珀荧光 CRT 系统语言",
        "default_target": "desktop",
        "preset": "retro-nostalgic",
        "css_module": "Module G",
        "primary_classes": [".atelier-retro-window", ".atelier-retro-titlebar", ".atelier-retro-btn"],
        "layout_archetype": "references/presets.md §9 retro-nostalgic 系统级复古语法完整性",
        "flow_cohesion": "references/design-contract.md §3 组件七态交互闭环矩阵（按压硬位移 translate(2px,2px)）",
        "scoped_exemptions": [
            "允许全面采用 0px 直角、横纹标题栏与零高斯模糊的 2px/4px 硬边像素投影，暗色态切换为琥珀荧光 CRT（#FFB000）",
        ],
        "forbidden_mixes": [
            "【系统语法自洽铁律】严禁一半现代毛玻璃圆角卡片、一半复古像素窗口混搭；非明确怀旧/合成器/创意专题严禁擅自选用本蓝图",
        ],
        "keywords": ["80年代", "80s", "90s", "复古", "怀旧", "像素", "crt", "macintosh", "老式电脑", "合成器", "retro"],
    },
}


def _configure_utf8_stdio() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            try:
                stream.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError, OSError):
                pass


ASCII_TERM_RE = re.compile(r"^[a-z0-9 .+-]+$")


def _keyword_in_query(keyword: str, query_lower: str) -> bool:
    """英文/ASCII 关键词采用完整词边界匹配（防止 'Apple' 误命中 'app'、'space' 误命中 'pc'），中文采用语义子串匹配。"""
    kw = keyword.strip().lower()
    if not kw:
        return False
    if ASCII_TERM_RE.fullmatch(kw):
        return bool(re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", query_lower))
    return kw in query_lower


def _infer_target_from_query(query: str) -> str | None:
    q = query.lower()
    if any(_keyword_in_query(k, q) for k in ("圆屏", "方屏", "硬件屏", "车载", "手表", "穿戴", "oled", "hud", "嵌入式")):
        return "hardware"
    has_web = any(_keyword_in_query(k, q) for k in ("官网", "落地页", "网站", "门户", "展览", "landing", "website", "web"))
    has_mobile = any(_keyword_in_query(k, q) for k in ("手机", "移动", "小程序", "app", "ios", "android", "h5", "触控"))
    has_desktop = any(_keyword_in_query(k, q) for k in ("桌面", "客户端", "electron", "tauri", "mac", "macos", "windows", "pc", "工作台", "三栏", "后台"))
    if has_mobile and has_desktop:
        return "hybrid"
    if has_web and not has_mobile and not has_desktop:
        return "web"
    if has_mobile:
        return "mobile"
    if has_desktop:
        return "desktop"
    if has_web:
        return "web"
    return None


def _match_blueprint_by_query(query: str) -> tuple[str | None, list[str], int]:
    q = query.lower()
    best_id: str | None = None
    best_score = 0
    matched_terms: list[str] = []

    for bp_id, bp in BLUEPRINTS.items():
        hits = [kw for kw in bp["keywords"] if _keyword_in_query(kw, q)]
        score = sum(len(kw) + 2 for kw in hits)
        if score > best_score:
            best_score = score
            best_id = bp_id
            matched_terms = hits

    return best_id, matched_terms, best_score


def extract_css_module_slice(module_id: str) -> str:
    """从 assets/atelier-craft.css 精确切片提取 :root + 指定 Module + 通用微交互，物理剔除无关材质模块。"""
    if not CRAFT_CSS_PATH.is_file():
        return ""
    raw = CRAFT_CSS_PATH.read_text(encoding="utf-8")
    header_re = re.compile(
        r"/\* -+\n\s*(Module [A-G]:[^\n]+|Shared Micro-Interaction[^\n]+)\n\s*-+ \*/"
    )
    matches = list(header_re.finditer(raw))
    if not matches:
        return raw

    root_prelude = raw[: matches[0].start()].strip()
    selected_blocks: list[str] = [root_prelude]

    for idx, match in enumerate(matches):
        block_start = match.start()
        block_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(raw)
        title = match.group(1)
        if title.startswith(f"{module_id}:") or title.startswith("Shared Micro-Interaction"):
            selected_blocks.append(raw[block_start:block_end].strip())

    return "\n\n".join(selected_blocks) + "\n"


def _recommend_ecosystem(bp_id: str, target_id: str) -> dict[str, str]:
    """根据业务域与目标载体，确定性推荐最契合的开源 UI 组件库、Icon 光学图标库及授权合规提示。"""
    if bp_id in {"multi-view-productivity", "fleet-and-ops-cockpit"}:
        return {
            "ui_libraries": (
                "React 新项目高定首选 shadcn/ui；重度复杂数据网格/多主题后台首选 PrimeVue (Vue) 或 PrimeReact (React)"
                "（超大型传统政务/ERP 可选 Ant Design v5 Token 定制，出海重排期大表可选 MUI X）；轻量纯 CSS 多主题可选 daisyUI"
            ),
            "icon_libraries": (
                "Tabler Icons (6000+ MIT 全行业垂直概念全覆盖) / Phosphor Icons (MIT 6 字重，磁贴用 Duotone、激活态用 Fill) / "
                "Remix Icon (Apache 2.0 中性 line/fill 成对)；通用紧凑按钮可用 Heroicons 20px Mini（仅 316 个不新增，超范围勿混搭，直接切 Lucide/Tabler）"
            ),
            "license_and_boundary_note": (
                "PrimeVue/PrimeReact 新主版本已转向 PrimeUI 分级许可（个人与非商业开源免费，商业团队超限须核对席位授权；旧 MIT 版永久保留 MIT）；"
                "若用 Font Awesome 动效/品牌图标，保留文件内注释即满足 CC BY 4.0 + MIT 合规署名；纯品牌 Logo 优先用 CC0 的 Simple Icons"
            ),
        }
    if bp_id in {"ai-notes-workbench", "swiss-single-utility"}:
        return {
            "ui_libraries": (
                "React/Electron/Tauri 首选 shadcn/ui (Radix + Tailwind 100% 掌控无框 Bento)；追求开箱丝滑毛玻璃浮层选 HeroUI；"
                "Vue 选 PrimeVue (Unstyled + tailwindcss-primeui)；单文件/轻量跨栈选 daisyUI 或 Atelier 原语 (.atelier-pill-select + .atelier-check)"
            ),
            "icon_libraries": (
                "Windows/办公文档工具首选 Fluent System Icons (MIT 4000+ 温润圆角 Regular/Filled)；跨端 AI 工具首选 Lucide (ISC 1600+) 或 "
                "Phosphor Icons (Duotone 双色调层次)；研发/Git 工具选 Octicons；零构建单文件可通过 Iconify 按需加载单一家族官方 SVG"
            ),
            "license_and_boundary_note": (
                "严禁手搓 90° 尖角闭合折线 SVG 或退回原生 <select>/<datalist>/未重置方框 checkbox；同项目只锁定 1 套功能图标家族确保线宽圆角统一"
            ),
        }
    if bp_id in {
        "emotional-data-app",
        "warm-family-and-reader",
        "bento-collab-and-spatial",
        "immersive-stage-and-booking",
        "editorial-commerce-and-media",
    }:
        return {
            "ui_libraries": (
                "C 端产品、现代高颜值应用与品牌营销页（React + RSC）首选 HeroUI（React Aria 无障碍 + 物理弹簧微动效）；"
                "极致自定义排版/画册选 shadcn/ui；轻量快速多主题交付选 daisyUI"
            ),
            "icon_libraries": (
                "Phosphor Icons (Light / Regular / Duotone 情感化层次最佳) / Heroicons (Tailwind 原生四档光学网格) / "
                "移动端混合应用选 Ionicons (iOS/Android 双态) 或 Material Symbols (可变字重填充过渡动画)；品牌徽标配 Simple Icons (CC0) 或 Font Awesome"
            ),
            "license_and_boundary_note": (
                "Heroicons 仅 316 个基础图标且不再新增，需要丰富生活/行业图标时整套换用 Phosphor 或 Lucide；Font Awesome 免费版需保留文件内版权注释（CC BY 4.0 + MIT）"
            ),
        }
    return {
        "ui_libraries": (
            "高定自定义界面选 shadcn/ui 或 daisyUI（纯 CSS 零运行时负担）；移动/硬件端消费 export_tokens.py --format client 原生主题常量"
        ),
        "icon_libraries": (
            "Phosphor Icons (6 字重适配精细仪表与触控块) / Lucide / Tabler Icons / Iconify 聚合按需检索（https://icon-sets.iconify.design）"
        ),
        "license_and_boundary_note": (
            "保持单一图标家族统一描边与圆角基因，禁止手绘粗糙直角多边形 SVG 与一切浏览器原生弹窗/方框表单控件"
        ),
    }


def resolve_blueprint(
    domain: str | None,
    query: str | None,
    target: str | None,
    preset_override: str | None,
    include_css: bool,
) -> dict[str, Any]:
    matched_keywords: list[str] = []
    confidence = "high"
    blueprint_locked = True
    routing_warning: str | None = None
    inferred_target = _infer_target_from_query(query) if query else None
    bp_id: str | None = None

    if domain:
        if domain not in BLUEPRINTS:
            valid = ", ".join(BLUEPRINTS.keys())
            raise ValueError(f"未知业务蓝图代号 '{domain}'。可选值：{valid}")
        bp_id = domain
    elif query and query.strip():
        matched_bp, matched_keywords, score = _match_blueprint_by_query(query)
        if matched_bp is None:
            confidence = "low"
            blueprint_locked = False
            bp_id = None
            routing_warning = (
                "未命中明确的行业蓝图关键词（confidence=low, blueprint_locked=false）；"
                "不硬锁定任何工作台或行业固定版式，仅提供端侧物理与 WCAG 2.2 AA 无障碍基线，请按产品实际信息结构自由组织布局（也可通过 --domain / --preset 显式指定）。"
            )
        else:
            bp_id = matched_bp
            confidence = "high" if (len(matched_keywords) >= 2 or score >= 8) else "medium"
    else:
        confidence = "low"
        blueprint_locked = False
        bp_id = None
        routing_warning = "未传入 --domain 或 --query（confidence=low, blueprint_locked=false）；不硬锁特定行业蓝图，建议传入业务描述以获得精确路由。"

    bp: dict[str, Any] | None = BLUEPRINTS[bp_id] if bp_id is not None else None

    canonical_target: str
    if target:
        t_key = TARGET_ALIASES.get(target.strip().lower())
        if t_key is None:
            valid_t = ", ".join(TARGET_CONSTRAINTS.keys())
            raise ValueError(f"未知目标载体 '{target}'。可选值：{valid_t}")
        canonical_target = t_key
    elif inferred_target:
        canonical_target = inferred_target
    elif bp is not None:
        canonical_target = bp["default_target"]
    else:
        canonical_target = "web"

    default_preset_by_target = {
        "hardware": "industrial-hud",
        "desktop": "precision-tool",
        "mobile": "precision-tool",
        "web": "precision-tool",
        "hybrid": "precision-tool",
    }
    locked_preset = bp["preset"] if bp is not None else default_preset_by_target[canonical_target]
    allowed_module = bp["css_module"] if bp is not None else PRESET_TO_DEFAULT_MODULE[locked_preset]
    compatibility_note: str | None = None

    if preset_override:
        p_clean = preset_override.strip().lower()
        if p_clean not in PRESET_TO_DEFAULT_MODULE:
            valid_p = ", ".join(PRESET_TO_DEFAULT_MODULE.keys())
            raise ValueError(f"未知预设覆盖 '{preset_override}'。可选预设：{valid_p}")
        if p_clean != locked_preset:
            compatibility_note = (
                f"已按显式指令将预设从默认 '{locked_preset}' 切换为 '{p_clean}'；"
                f"为防止材质混搭冲突，允许的光学模块已同步重锁定为 '{PRESET_TO_DEFAULT_MODULE[p_clean]}'。"
            )
            locked_preset = p_clean
            allowed_module = PRESET_TO_DEFAULT_MODULE[p_clean]

    excluded_modules = [
        f"{m_id}（{desc}）" for m_id, desc in ALL_MODULES.items() if m_id != allowed_module
    ]
    t_spec = TARGET_CONSTRAINTS[canonical_target]

    if bp is not None:
        rec_classes = bp["primary_classes"] if not compatibility_note else []
        protagonist = bp.get(
            "domain_protagonist",
            "必须在主视口呈现具象的业务核心视觉主角（严禁仅放 3 行干瘪文字列表或虚线空预览占位框）",
        )
        scoped_exemptions = bp["scoped_exemptions"]
        forbidden_mixes = bp["forbidden_mixes"]
        targeted_reading = [
            f"references/presets.md（仅读 `{locked_preset}` 章节）",
            bp["layout_archetype"],
            "references/stack-adapters.md §1–§2（开源 UI 组件库与 Icon 光学图标选型矩阵）",
            bp["flow_cohesion"],
            t_spec["reference_section"],
        ]
        eco_bp_id = bp["id"]
        bp_title = bp["title"]
    else:
        rec_classes = [".atelier-interactive"]
        protagonist = "围绕产品真实核心内容自由构建信息层级与版式，不强套 5 块 Bento 工作台或固定行业骨架。"
        scoped_exemptions = [
            "低置信度开放基线：允许根据品牌与内容属性自由选择栅格、单列叙事或功能布局，只需满足 WCAG 2.2 AA 对比度与端侧热区/键盘可达性",
        ]
        forbidden_mixes = [
            "严禁死黑 #000000 背景、高饱和赛博蓝紫霓虹渐变或将多种冲突材质模块混搭在同一页面",
        ]
        targeted_reading = [
            f"references/presets.md（可参考 `{locked_preset}` 或按产品调性另选预设）",
            "references/design-contract.md §2–§3（语义令牌与组件交互状态闭环）",
            t_spec["reference_section"],
        ]
        eco_bp_id = "unmatched"
        bp_title = "未锁定特定行业蓝图（开放式端侧与无障碍基线）"

    result: dict[str, Any] = {
        "blueprint_id": bp_id,
        "blueprint_locked": blueprint_locked,
        "blueprint_title": bp_title,
        "confidence": confidence,
        "matched_keywords": matched_keywords,
        "routing_warning": routing_warning,
        "target": t_spec,
        "locked_preset": locked_preset,
        "preset_locked": blueprint_locked or bool(preset_override),
        "token_command": f"python scripts/export_tokens.py --preset {locked_preset} --format css",
        "allowed_css_module": {
            "module_id": allowed_module,
            "description": ALL_MODULES[allowed_module],
            "recommended_classes": rec_classes,
        },
        "domain_protagonist": protagonist,
        "excluded_css_modules": excluded_modules,
        "recommended_ecosystem": _recommend_ecosystem(eco_bp_id, canonical_target),
        "scoped_exemptions": scoped_exemptions,
        "forbidden_mixes": forbidden_mixes,
        "targeted_reading": targeted_reading,
        "compatibility_note": compatibility_note,
    }
    if include_css:
        result["extracted_css"] = extract_css_module_slice(allowed_module)
    return result


def _render_human(plan: dict[str, Any]) -> str:
    t = plan["target"]
    mod = plan["allowed_css_module"]
    bp_label = plan["blueprint_id"] or "unmatched (未硬锁)"
    preset_verb = "锁定预设" if plan.get("preset_locked", True) else "建议基线预设"
    lines = [
        f"=== Huangjue UI Atelier 确定性执行蓝图：{bp_label} ({plan['blueprint_title']}) [置信度: {plan['confidence']}] ===",
        f"• 锁定载体：{t['target_id']} — {t['label']} | 基准视口：{t['viewport_baseline']} | 最小热区：{t['min_hit_target']}",
        f"• {preset_verb}：{plan['locked_preset']}  (令牌导出：`{plan['token_command']}`)",
        f"• 唯一允许 CSS 材质模块：{mod['module_id']} — {mod['description']}",
    ]
    if plan.get("routing_warning"):
        lines.append(f"• 低置信度提示：{plan['routing_warning']}")
    if mod["recommended_classes"]:
        lines.append(f"  推荐样式原语：{', '.join(mod['recommended_classes'])}")
    eco = plan["recommended_ecosystem"]
    lines.append(f"• 推荐 UI 组件库选型：{eco['ui_libraries']}")
    lines.append(f"• 推荐 Icon 光学图标库：{eco['icon_libraries']}")
    lines.append(f"  选型与授权注意：{eco['license_and_boundary_note']}")
    lines.append(f"• 必配业务视觉主角：{plan['domain_protagonist']}")
    if plan["compatibility_note"]:
        lines.append(f"• 预设覆盖提示：{plan['compatibility_note']}")
    lines.append("• 语境豁免白名单（允许使用的光学/色彩手法）：")
    for item in plan["scoped_exemptions"]:
        lines.append(f"  + {item}")
    lines.append("• 互斥禁用红线（严禁跨风格串味混搭）：")
    for item in plan["forbidden_mixes"]:
        lines.append(f"  - {item}")
    lines.append("• 端侧物理必守规则：")
    for item in t["physical_rules"]:
        lines.append(f"  * {item}")
    lines.append("• 最小按需阅读路径（无需通读其余无关行业章节）：")
    for idx, ref in enumerate(plan["targeted_reading"], start=1):
        lines.append(f"  {idx}. {ref}")
    if "extracted_css" in plan:
        lines.extend(["", "/* --- 按需提取的纯净单模块光学 CSS 原语 --- */", plan["extracted_css"].rstrip()])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="根据业务场景与目标载体，确定性锁定唯一预设、唯一 CSS 光学模块、豁免边界与最小阅读路径"
    )
    parser.add_argument(
        "--domain",
        default=None,
        help="精确业务蓝图代号（运行 --list 查看全部 13 类正交业务蓝图）",
    )
    parser.add_argument(
        "--query",
        default=None,
        help="自然语言需求描述（如 '三栏AI笔记和任务管理桌面端' 或 '柔和玻璃睡眠数据App'）",
    )
    parser.add_argument(
        "--target",
        default=None,
        help="目标载体：desktop | mobile | web | hybrid | hardware（未传时自动从需求或蓝图推导）",
    )
    parser.add_argument(
        "--preset",
        default=None,
        help="可选：显式指定预设覆盖并自动重锁对应 CSS 材质模块，防止混搭",
    )
    parser.add_argument(
        "--include-css",
        action="store_true",
        help="直接切片输出当前唯一允许的 CSS 光学材质模块源码，物理屏蔽其余 6 类材质",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        dest="list_blueprints",
        help="列出全部正交业务蓝图、默认载体、锁定预设与对应 CSS 模块",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="以结构化 JSON 输出完整执行蓝图",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_blueprints:
        items = [
            {
                "id": bp["id"],
                "title": bp["title"],
                "default_target": bp["default_target"],
                "preset": bp["preset"],
                "css_module": bp["css_module"],
            }
            for bp in BLUEPRINTS.values()
        ]
        if args.as_json:
            print(json.dumps({"blueprints": items}, ensure_ascii=False, indent=2))
        else:
            for item in items:
                print(
                    f"- {item['id']} [{item['default_target']}] -> preset={item['preset']}, css={item['css_module']}\n"
                    f"  {item['title']}"
                )
        return 0

    try:
        plan = resolve_blueprint(
            domain=args.domain,
            query=args.query,
            target=args.target,
            preset_override=args.preset,
            include_css=args.include_css,
        )
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(_render_human(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
