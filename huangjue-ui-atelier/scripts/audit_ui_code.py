#!/usr/bin/env python3
"""Huangjue UI Atelier 静态界面代码审计工具。

仅依赖 Python 3.10+ 标准库，自动扫描前端、桌面与移动端 UI 代码中的典型“AI 味”特征、
非标尺魔法间距、纯黑背景硬编码、移动端视口高度隐患与基础无障碍属性缺失。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SUPPORTED_EXTENSIONS = {
    ".html",
    ".css",
    ".scss",
    ".js",
    ".mjs",
    ".jsx",
    ".tsx",
    ".vue",
    ".svelte",
    ".dart",
    ".wxml",
    ".wxss",
}
SKIP_FILE_SUFFIXES = (
    ".min.js",
    ".min.css",
    ".config.js",
    ".config.mjs",
    ".test.js",
    ".spec.js",
)
DEFAULT_EXCLUDES = {
    ".git",
    "node_modules",
    "dist",
    "build",
    ".next",
    ".venv",
    "venv",
    "__pycache__",
}

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]"
)

EMOJI_CHROME_TAGS = {"button", "nav", "aside", "header", "h1", "h2", "h3", "h4", "h5", "h6", "th", "label", "summary"}
EMOJI_USER_CONTENT_TAGS = {"p", "blockquote", "article", "textarea", "pre"}
EMOJI_CHROME_ATTR_RE = re.compile(
    r"\b(?:icon|badge|logo|brand|nav|tab|menu|btn|tile|pill|status|title|heading|toolbar)\b",
    re.IGNORECASE,
)
EMOJI_USER_CONTENT_ATTR_RE = re.compile(
    r"\b(?:message|msg|chat|comment|reply|bio|post|quote|greeting|reaction|transcript|bubble|feed|conversation|dialog-body|prose|markdown)\b",
    re.IGNORECASE,
)
EMOJI_INLINE_CHROME_CODE_RE = re.compile(
    r"\b(?:icon|badge|logo|brand|nav|tab|tabs|menu|btn|button|title|heading|status|label)\b\s*[:=]",
    re.IGNORECASE,
)
EMOJI_INLINE_CONTENT_CODE_RE = re.compile(
    r"\b(?:message|msg|chat|comment|reply|bio|post|quote|greeting|transcript|bubble|feed)\w*\s*[:=]",
    re.IGNORECASE,
)
HTML_TAG_TOKEN_RE = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9:-]*)\b([^>]*?)(/?)>", re.DOTALL)
VOID_HTML_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
HTML_ELEMENT_PRESENCE_RE = re.compile(r"<[a-zA-Z][a-zA-Z0-9-]*\b")

FAKE_TEST_ID_RE = re.compile(r"(?:[A-Z]{1,5}-)?(?:TEST|DEMO|MOCK)-(?:[A-Z]{1,5}-)?\d{2,}")

PSEUDO_GLYPH_ICON_RE = re.compile(
    "["
    "\u25A0-\u25FF"
    "\u2315\u2304\u2318\u2328\u238B\u2399"
    "\u23F0-\u23FA"
    "]"
)

EYEBROW_SLOP_RE = re.compile(
    r"(?:>\s*|['\"`])"
    r"(?:0[1-9]\s*/\s*[A-Z][A-Z0-9 &_-]{2,}|[A-Z][A-Z0-9 &_-]{3,}\s*/\s*(?:0[1-9]\d*|[\u4e00-\u9fff]{2,}))"
    r"(?:\s*<|['\"`])"
)

ALLCAPS_EYEBROW_TAG_RE = re.compile(
    r"<(?:span|div|p|small)\b[^>]*class=['\"][^'\"]*\b(?:[a-z]+-)?eyebrow\b[^'\"]*['\"][^>]*>"
    r"(?:\s*[A-Z][A-Z0-9 &_-]{3,}\s*|[^\n<]*['\"][A-Z][A-Z0-9 &_-]{3,}['\"][^\n<]*)"
    r"</(?:span|div|p|small)>"
)

NTH_CHILD_BADGE_COLOR_RE = re.compile(
    r":nth-(?:child|of-type)\(\s*\d*n[^)]*\)\s+[^{,\n]*\b(?:badge|tag|status|chip|filetype)\b[^{]*\{[^}]*\b(?:background|background-color|color)\s*:",
    re.IGNORECASE,
)

NAV_CONTAINER_RE = re.compile(
    r"<(aside|nav)\b([^>]*)>(.*?)</\1>",
    re.IGNORECASE | re.DOTALL,
)
MOBILE_ONLY_NAV_ATTR_RE = re.compile(
    r"\b(?:mobile|drawer|md:hidden|lg:hidden|sm:hidden)\b",
    re.IGNORECASE,
)
NAV_ROUTE_ATTR_RE = re.compile(
    r"\b(data-page|data-route|data-tab)\s*=\s*['\"]([^'\"]+)['\"]",
    re.IGNORECASE,
)

NAV_INDEX_CLICHE_RE = re.compile(
    r"<(?:span|i)\b[^>]*class=['\"][^'\"]*(?:nav-tail|nav-index)[^'\"]*['\"][^>]*>\s*0[1-9]\s*</(?:span|i)>|"
    r"<button\b[^>]*data-page=[^>]*>[^\n]*?<(?:i|span)\b[^>]*>\s*0[1-9]\s*</(?:i|span)>\s*</button>"
)

HOLLOW_PREVIEW_RE = re.compile(
    r"(?:原件预览区域|文档预览占位|预览占位区|图表占位区|DOCUMENT\s+PREVIEW\s*<)",
    re.IGNORECASE,
)

PROTOTYPE_DISCLAIMER_RE = re.compile(
    r"(?:"
    r"设计评审版|内部评审版|评审演示版|界面评审|仅供评审|评审专用|原型演示|交互原型|交互演示模式|演示模式|演示操作|"
    r"沙盒(?:预览|演示|环境|模式)|"
    r"交互体验\s*[：:]|交互练习\s*[：:]|(?:演练|练习)(?:内容|材料|设备|环境|模式|状态)|"
    r"示例数据|虚构数据|虚构资料|虚构材料|虚构样例|样例数据|示例材料|添加示例|示例批次|示例项目|示例预览|示例结果|"
    r"模拟结果|模拟处理|模拟提交|模拟保存|模拟使用|模拟批次|"
    r"(?:材料|模板|设备)均为(?:演练|练习|示意|虚拟)|"
    r"纸面为示意|版式示意|示意纸面|纸张仅展示版式|不展示原始内容|不代表源文件内容|示意\s*[·・]\s*非真实|非真实预览|仅供界面演示|仅供演示|"
    r"未连接(?:真实|实体)[^\n<\"'`]{0,14}(?:设备|文件|打印|数据库|后端|AI)|"
    r"(?:本演示|演示版|原型|当前演示)不连接(?:本地|真实|实体)?(?:文件|设备|打印|数据库|AI)|"
    r"不连接(?:真实|实体)(?:文件|设备|打印|数据库|后端|AI)|"
    r"不会(?:改动|修改|读写)(?:电脑|本机|本地)文件|"
    r"不(?:会)?向(?:真实|实体)?打印机发送任务|不代表真实证照|"
    r"(?:[A-Z]{1,5}-)?(?:TEST|DEMO|MOCK)-(?:[A-Z]{1,5}-)?\d{2,}"
    r")"
)

TOKEN_FILE_NAMES = {"tokens.css", "design-tokens.css", "atelier-tokens.css"}
EXPORTED_TOKEN_SIGNATURE_RE = re.compile(
    r"(?:Huangjue UI Atelier\s*[—-]\s*Preset:|--bg-canvas\s*:.*--accent-primary\s*:)",
    re.DOTALL,
)
CORE_TOKEN_USAGE_RE = re.compile(
    r"var\(\s*--(?:bg-canvas|bg-surface|bg-elevated|text-primary|text-secondary|accent-primary|accent-lime|radius-lg)\b"
)

RAW_NATIVE_SELECT_RE = re.compile(r"<select\b", re.IGNORECASE)

RAW_NATIVE_PICKER_OR_DATALIST_RE = re.compile(
    r"(?:<datalist\b|<input\b[^>]*\blist\s*=|<input\b[^>]*\btype\s*=\s*['\"](?:date|datetime-local|month|week|time|color)['\"])",
    re.IGNORECASE,
)
CHECKBOX_OR_RADIO_INPUT_RE = re.compile(
    r"<input\b[^>]*\btype\s*=\s*['\"](?:checkbox|radio)['\"]",
    re.IGNORECASE,
)
CUSTOM_CHECK_RESET_RE = re.compile(
    r"(?:appearance\s*:\s*none|-webkit-appearance\s*:\s*none|\bappearance-none\b|\batelier-check\b|\bsr-only\b)",
    re.IGNORECASE,
)

SVG_PATH_D_RE = re.compile(r"<path\b[^>]*\bd\s*=\s*['\"]([^'\"]+)['\"]", re.IGNORECASE)
STRAIGHT_CLOSED_POLYGON_D_RE = re.compile(r"^\s*[Mm][\d\s,.\-+lLhHvV]+[zZ]\s*$")
STRAIGHT_SEGMENT_CMD_RE = re.compile(r"[lLhHvV]")

MECHANICAL_BREADCRUMB_RE = re.compile(
    r"(?:>\s*(?:工作台|工作空间|工作区|主工作区|首页|主界面|控制台|主菜单|主导航)\s*</(?:span|a|div|small)>\s*(?:<(?:span|i|svg)[^>]*>\s*[/›»>]\s*</(?:span|i|svg)>|[/›»>]))|"
    r"(?:class=['\"][^'\"]*\b(?:breadcrumbs?|crumb-bar|page-crumb)\b[^'\"]*['\"][^>]*>\s*(?:<button[^>]*>.*?</button>\s*)?<(?:span|a|small)[^>]*>\s*(?:工作台|工作空间|工作区|首页|主界面)\s*</(?:span|a|small)>)",
    re.IGNORECASE,
)

SIDE_RAIL_RE = re.compile(r"<aside\b", re.IGNORECASE)
REDUNDANT_TOPLEFT_WORDMARK_RE = re.compile(
    r"<header\b[^>]*>.*?<(?:div|span|a)\b[^>]*class=['\"][^'\"]*\b(?:wordmark|topbar-brand|header-brand|app-title|brand-title)\b[^'\"]*['\"]",
    re.IGNORECASE | re.DOTALL,
)

WIREFRAME_PAPER_LINE_RE = re.compile(
    r"class=['\"][^'\"]*\b(?:paper-line|mini-line|line\s+short)\b[^'\"]*['\"]"
)

RAW_TEXT_CHROME_ICON_RE = re.compile(
    r"(?:<button\b[^>]*>\s*(?:[?？×✕!＋+−\-‹›<>]|x|X)\s*</button>)|"
    r"(?:<(?:div|span)\b[^>]*class=['\"][^'\"]*\b(?:brand|mark|logo|brand-icon|app-logo)\b[^'\"]*['\"][^>]*>\s*(?:[A-Za-z0-9]|[\u4e00-\u9fff])\s*</(?:div|span)>)"
)

LEFT_BORDER_STRIPE_RE = re.compile(
    r"(?:\bborder-(?:left|inline-start)(?:-width)?\s*:\s*(?:[2-9]|\d{2,})(?:\.\d+)?px\b|"
    r"\bborder-l-(?:[2-9]|\d{2,}|\[(?:[2-9]|\d{2,})px\])\b)",
    re.IGNORECASE,
)
LEFT_INSET_SHADOW_STRIPE_RE = re.compile(
    r"\binset\s+(?:[2-9]|\d{2,})(?:\.\d+)?px\s+0(?:px)?(?:\s+0(?:px)?){0,2}\s+"
    r"(?:#|rgb|hsl|oklch|var\(|color-mix|[a-zA-Z]{3,})",
    re.IGNORECASE,
)
FLEX_MARGIN_AUTO_DRIFT_RE = re.compile(
    r"(?:^|[}\s,])(?:main|\.main|\.workspace|\.content|\.shell|\.app-main)\s*\{[^}\n]*\bmargin\s*:\s*auto\s*(?:;|})",
    re.IGNORECASE,
)
VECTOR_ICON_PRESENCE_RE = re.compile(
    r"(?:<svg\b|<Icon\b|<iconify-icon\b|\blucide-|\b@heroicons/|\b@phosphor-icons/|\b@tabler/icons|\bremixicon\b|\b@fluentui/react-icons)",
    re.IGNORECASE,
)
PILL_RAIL_BLOCK_RE = re.compile(
    r"<(aside|nav)\b[^>]*class=['\"][^'\"]*\b(?:atelier-pill-rail|pill-rail|rail)\b[^'\"]*['\"][^>]*>(.*?)</\1>",
    re.IGNORECASE | re.DOTALL,
)
INLINE_CHECK_LABEL_RE = re.compile(
    r"<label\b([^>]*)>\s*<input\b[^>]*\btype\s*=\s*['\"](?:checkbox|radio)['\"][^>]*>\s*[^\s<]",
    re.IGNORECASE,
)
LABEL_FLEX_ALIGN_CSS_RE = re.compile(
    r"(?:\batelier-check-label\b|(?:^|[},;\s])label\s*\{[^}]*\bdisplay\s*:\s*(?:inline-)?flex\b)",
    re.IGNORECASE | re.DOTALL,
)
DESKTOP_FIXED_HEIGHT_RE = re.compile(
    r"(?:\batelier-desktop-shell\b|(?<![-\w])height\s*:\s*(?:100dvh|calc\(\s*100dvh)\b|\bh-dvh\b)",
    re.IGNORECASE,
)
SHELL_MIN_HEIGHT_100DVH_RE = re.compile(
    r"(?:body|\.app|\.shell|\.workbench|\.atelier-airy-canvas)[^{]*\{[^}]*\bmin-height\s*:\s*100dvh\b",
    re.IGNORECASE,
)

CSS_NEGATIVE_MARGIN_TOP_RE = re.compile(r"\bmargin-top\s*:\s*-(\d+)px\b", re.IGNORECASE)
TAILWIND_NEGATIVE_MT_SCALE_RE = re.compile(r"(?<![-\w])-mt-(\d+)\b")
TAILWIND_NEGATIVE_MT_ARB_RE = re.compile(r"(?<![-\w])-mt-\[(\d+)px\]")

SCROLL_OVERFLOW_RE = re.compile(
    r"(?:\boverflow(?:-y|-x)?\s*:\s*(?:auto|scroll)\b|\boverflow-(?:y-|x-)?(?:auto|scroll)\b)",
    re.IGNORECASE,
)
CUSTOM_SCROLLBAR_POLISH_RE = re.compile(
    r"(?:scrollbar-width\s*:|::-webkit-scrollbar\b|\batelier-thin-scroll\b|\bscrollbar-thin\b)",
    re.IGNORECASE,
)

NEON_GRADIENT_PATTERNS = (
    re.compile(
        r"bg-gradient-to-(?:[a-z]{1,2})\b[^\n\"'`]*\b(?:from|via|to)-(?:indigo|purple|violet|fuchsia)-\d{2,3}\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bfrom-(?:indigo|purple|violet|fuchsia)-\d{2,3}\b[^\n\"'`]*\b(?:via|to)-(?:indigo|purple|violet|fuchsia|pink)-\d{2,3}\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"linear-gradient\([^)]*(?:#6366f1|#8b5cf6|#a855f7|#ec4899|indigo|purple|violet|fuchsia)[^)]*\)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bshadow-(?:indigo|purple|violet|fuchsia)-\d{2,3}(?:/\d+)?\b",
        re.IGNORECASE,
    ),
)

FAKE_COPY_RE = re.compile(
    r"(?:"
    r"\bLorem\s+ipsum\b|"
    r"\bAcme\s+Corp\b|"
    r"\bUnlock\s+your\s+potential\b|"
    r"\b99\.9[89]%\s*(?:Uptime|SLA)\b|"
    r"\bScroll\s+to\s+explore\b|"
    r"全方位赋能|"
    r"颠覆式一站式"
    r")",
    re.IGNORECASE,
)

TAILWIND_ARBITRARY_SPACING_RE = re.compile(
    r"\b(?:-?(?:p|px|py|pt|pr|pb|pl|m|mx|my|mt|mr|mb|ml|gap|space-x|space-y))-\[(\d+)px\]"
)
CSS_SPACING_PROP_RE = re.compile(
    r"\b(?:padding(?:-(?:top|right|bottom|left))?|margin(?:-(?:top|right|bottom|left))?|gap)\s*:\s*([^;}\n]+)"
)
PX_TOKEN_RE = re.compile(r"(?<![-\w])(\d+)px\b")
ALLOWED_SUB_STEPS = {0, 1, 2, 6, 10, 14, 18}

PURE_BLACK_BG_PATTERNS = (
    re.compile(r"\bbg-black\b(?!/\d)"),
    re.compile(r"\bbg-\[#000(?:000)?\]", re.IGNORECASE),
    re.compile(
        r"\b(?:background|background-color|backgroundColor)\s*[:=]\s*['\"]?#000(?:000)?\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bbackgroundColor\s*:\s*Colors\.black\b"),
)

UNSAFE_VIEWPORT_PATTERNS = (
    re.compile(r"\b(?:min-)?h-screen\b"),
    re.compile(r"\b(?:min-)?height\s*:\s*100vh\b", re.IGNORECASE),
)

BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/|<!--.*?-->", re.DOTALL)
IMG_TAG_RE = re.compile(r"<img\b([^>]*?)/?>", re.IGNORECASE | re.DOTALL)
ICON_ONLY_BUTTON_RE = re.compile(
    r"<button\b([^>]*)>\s*<(?:svg|Icon|[A-Z][A-Za-z0-9]*Icon)\b[^>]*?(?:/>|>.*?</(?:svg|Icon|[A-Z][A-Za-z0-9]*Icon)>)\s*</button>",
    re.DOTALL,
)
CRAFT_DEPTH_OR_MOTION_RE = re.compile(
    r"(?:transition|animation|@keyframes|cubic-bezier|ease-out|active:scale|hover:|"
    r"backdrop-filter|backdrop-blur|radial-gradient|inset\s+0\s+1px|--shadow-|atelier-)",
    re.IGNORECASE,
)
INTERACTIVE_SURFACE_RE = re.compile(
    r"(?:<button\b|\bonClick\b|\bonPress\b|Pressable\b|ElevatedButton\b|TextButton\b)",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class AuditDiagnostic:
    rule_id: str
    severity: str
    file: str
    line: int
    message: str


def _mask_preserving_newlines(match: re.Match[str]) -> str:
    return "".join("\n" if ch == "\n" else " " for ch in match.group(0))


def _strip_comments(raw: str) -> str:
    masked = BLOCK_COMMENT_RE.sub(_mask_preserving_newlines, raw)
    cleaned_lines: list[str] = []
    for line in masked.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("//"):
            cleaned_lines.append("")
        else:
            cleaned_lines.append(line)
    return "\n".join(cleaned_lines)


def _line_of_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _is_off_grid_px(px_val: int) -> bool:
    if px_val in ALLOWED_SUB_STEPS:
        return False
    return px_val % 4 != 0


def _build_emoji_chrome_offsets(cleaned: str) -> set[int]:
    """基于跨行标签栈与代码上下文判定哪些 Emoji 位于 UI 控件/导航/标题壳层（需拦截），豁免跨行聊天/正文语料。"""
    if not EMOJI_RE.search(cleaned):
        return set()

    # 构建标签区间栈
    tag_events: list[tuple[int, str, str, str]] = []
    for m in HTML_TAG_TOKEN_RE.finditer(cleaned):
        is_close, raw_name, attrs, self_close = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if self_close or raw_name in VOID_HTML_TAGS:
            continue
        tag_events.append((m.start(), "close" if is_close else "open", raw_name, attrs))

    flagged_offsets: set[int] = set()
    stack: list[tuple[str, str]] = []
    ev_idx = 0

    for em in EMOJI_RE.finditer(cleaned):
        pos = em.start()
        while ev_idx < len(tag_events) and tag_events[ev_idx][0] < pos:
            _, kind, tname, tattrs = tag_events[ev_idx]
            if kind == "open":
                stack.append((tname, tattrs))
            else:
                for rev_i in range(len(stack) - 1, -1, -1):
                    if stack[rev_i][0] == tname:
                        del stack[rev_i:]
                        break
            ev_idx += 1

        line_start = cleaned.rfind("\n", 0, pos) + 1
        line_end = cleaned.find("\n", pos)
        if line_end == -1:
            line_end = len(cleaned)
        line_str = cleaned[line_start:line_end]

        # 1) 检查祖先标签栈：若最近语义容器属于聊天/评论/正文且非显式按钮/标题壳层，直接豁免（支持任意多行换行）
        in_user_container = False
        in_chrome_container = False
        for tname, tattrs in reversed(stack):
            has_chrome_attr = bool(EMOJI_CHROME_ATTR_RE.search(tattrs))
            has_user_attr = bool(EMOJI_USER_CONTENT_ATTR_RE.search(tattrs))
            if tname in EMOJI_CHROME_TAGS or has_chrome_attr:
                in_chrome_container = True
                break
            if has_user_attr or (tname in EMOJI_USER_CONTENT_TAGS and not has_chrome_attr):
                in_user_container = True
                break

        if in_user_container:
            continue

        # 2) 检查 JS/TS 变量与对象属性上下文（支持多行模板字符串）
        context_window = cleaned[max(0, pos - 240) : pos]
        if EMOJI_INLINE_CONTENT_CODE_RE.search(line_str) or EMOJI_INLINE_CONTENT_CODE_RE.search(context_window):
            continue

        if (
            in_chrome_container
            or EMOJI_CHROME_ATTR_RE.search(line_str)
            or EMOJI_INLINE_CHROME_CODE_RE.search(line_str)
            or EMOJI_INLINE_CHROME_CODE_RE.search(context_window)
        ):
            flagged_offsets.add(pos)

    return flagged_offsets


def scan_file(
    file_path: Path,
    display_path: str,
    *,
    mode: str = "production",
    allow_native_controls: bool = False,
) -> tuple[list[AuditDiagnostic], bool]:
    try:
        raw = file_path.read_text(encoding="utf-8-sig")
    except (UnicodeDecodeError, OSError) as exc:
        return (
            [
                AuditDiagnostic(
                    rule_id="audit.unreadable-file",
                    severity="error",
                    file=display_path,
                    line=1,
                    message=f"文件无法按 UTF-8 解码或读取失败（{exc.__class__.__name__}），不能计入有效通过文件。",
                )
            ],
            False,
        )

    cleaned = _strip_comments(raw)
    if not cleaned.strip():
        return (
            [
                AuditDiagnostic(
                    rule_id="audit.empty-file",
                    severity="error",
                    file=display_path,
                    line=1,
                    message="文件内容为空或仅包含注释，不能判定为有效 UI 源码。",
                )
            ],
            True,
        )

    if file_path.suffix.lower() == ".html" and not HTML_ELEMENT_PRESENCE_RE.search(cleaned):
        return (
            [
                AuditDiagnostic(
                    rule_id="audit.invalid-html",
                    severity="error",
                    file=display_path,
                    line=1,
                    message="HTML 文件中未检测到任何有效 HTML 元素标签，不能判定为有效界面。",
                )
            ],
            True,
        )

    lines = cleaned.splitlines()
    findings: list[AuditDiagnostic] = []
    flagged_emoji_lines = {_line_of_offset(cleaned, off) for off in _build_emoji_chrome_offsets(cleaned)}

    for idx, line in enumerate(lines, start=1):
        if not line.strip():
            continue

        emoji_match = EMOJI_RE.search(line)
        if emoji_match and idx in flagged_emoji_lines:
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.emoji-icon",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        f"检测到 UI 控件、导航或标题中包含 Emoji 字符 '{emoji_match.group(0)}'；"
                        "禁止用 Emoji 充当功能、导航或标题图标（跨行聊天消息与用户正文语料已豁免），请改用统一描边的矢量图标库。"
                    ),
                )
            )

        glyph_match = PSEUDO_GLYPH_ICON_RE.search(line)
        if glyph_match:
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.pseudo-glyph-icon",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        f"检测到用粗糙 Unicode 几何/符号字符 '{glyph_match.group(0)}' 冒充矢量图标；"
                        "严禁用文本符号替代图标，请改用 1.5px–1.75px 统一描边的 <svg> 或标准矢量图标组件。"
                    ),
                )
            )

        eyebrow_match = EYEBROW_SLOP_RE.search(line)
        allcaps_eyebrow_match = ALLCAPS_EYEBROW_TAG_RE.search(line)
        nav_idx_match = NAV_INDEX_CLICHE_RE.search(line)
        if eyebrow_match or allcaps_eyebrow_match or nav_idx_match:
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.eyebrow-and-index-cliche",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到全大写英文装饰眉标（如 .eyebrow 'FORMAT SETTINGS' / 'SECTION / 01'）或导航栏 '01/02' 尾号套路；"
                        "现代软件卡片建议直接使用干净克制的业务标题，避免在每个标题头顶堆砌全大写英文翻译眉标。"
                    ),
                )
            )

        if NTH_CHILD_BADGE_COLOR_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="craft.nth-child-random-color",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到使用 :nth-child / :nth-of-type 按行号给徽章或状态标签伪随机循环刷色；"
                        "色彩必须严格绑定真实数据类型与状态属性（如 .is-doc / .is-sheet / .is-pdf），严禁同一类型因行号不同变色。"
                    ),
                )
            )

        if HOLLOW_PREVIEW_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.hollow-preview-box",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到空洞的‘原件/图表预览占位框’套路；严禁用虚线空框应付核心业务对象，"
                        "必须构建真实可感知的业务视觉主角（如微缩 A4 排版纸张画布、带高亮识别框的单据切片或真实数据微图）。"
                    ),
                )
            )

        if mode == "production":
            disclaimer_match = PROTOTYPE_DISCLAIMER_RE.search(line)
            if disclaimer_match:
                findings.append(
                    AuditDiagnostic(
                        rule_id="anti-slop.prototype-disclaimer",
                        severity="error",
                        file=display_path,
                        line=idx,
                        message=(
                            f"生产视图模式（--mode production）下检测到演示/练习免责字样 '{disclaimer_match.group(0)}'；"
                            "正式界面请将环境说明写入 README/使用说明.md（若为外部独立沙盒演示需提示未连真实打印/支付设备，请使用 --mode prototype）。"
                        ),
                    )
                )
        else:
            fake_id_match = FAKE_TEST_ID_RE.search(line)
            if fake_id_match:
                findings.append(
                    AuditDiagnostic(
                        rule_id="anti-slop.prototype-disclaimer",
                        severity="error",
                        file=display_path,
                        line=idx,
                        message=(
                            f"检测到机械测试假编号 '{fake_id_match.group(0)}'；即使在沙盒原型模式下也请使用贴近真实业务的规范编号。"
                        ),
                    )
                )

        if MECHANICAL_BREADCRUMB_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.mechanical-breadcrumb",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到扁平一级页面左上角机械拼接的伪层级面包屑（如 '工作空间 / XXX'）；"
                        "一级模块视图建议保持左上清爽，面包屑仅在钻入 3 层以上真实目录树/子空间时使用。"
                    ),
                )
            )

        if WIREFRAME_PAPER_LINE_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.wireframe-paper-line",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到用灰色假横条（.paper-line / .mini-line）敷衍文档/证照预览；"
                        "请改用现代结构化元数据软托盘或真实排版段落，严禁画线框灰条凑数。"
                    ),
                )
            )

        if not allow_native_controls and RAW_NATIVE_SELECT_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="craft.raw-native-select",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到使用浏览器原生 <select> 下拉框（功能可用，属高定视觉一致性建议）；桌面高定界面建议改用组件库 Select/Popover 或 .atelier-pill-select"
                        "（若为移动原生选择器或特定无障碍表单场景，可显式传入 --allow-native-controls）。"
                    ),
                )
            )

        if not allow_native_controls and RAW_NATIVE_PICKER_OR_DATALIST_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="craft.raw-native-control",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到使用浏览器原生 <datalist> 或系统原生日期/颜色弹窗控件（input[list] / type='date|time|color'，属视觉一致性建议）；"
                        "高定桌面界面建议改用组件库 Popover/DatePicker 或自定义圆角筛选浮层（特需场景可传 --allow-native-controls）。"
                    ),
                )
            )

        for path_match in SVG_PATH_D_RE.finditer(line):
            d_val = path_match.group(1)
            if (
                STRAIGHT_CLOSED_POLYGON_D_RE.match(d_val)
                and len(STRAIGHT_SEGMENT_CMD_RE.findall(d_val)) >= 3
            ):
                findings.append(
                    AuditDiagnostic(
                        rule_id="craft.crude-handdrawn-svg",
                        severity="warning",
                        file=display_path,
                        line=idx,
                        message=(
                            f"检测到手搓 90° 尖角闭合折线 SVG 路径（d='{d_val}'，零圆角弧度与视觉重心校准）；"
                            "请接入标准开源图标库（Heroicons / Lucide / Phosphor Duotone / Fluent / Iconify）或使用带 rx / a 圆弧的双色调光学图标。"
                        ),
                    )
                )
                break

        if RAW_TEXT_CHROME_ICON_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.raw-text-chrome-icon",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到使用单个裸文本字符（如 '文' / 'W' / '?' / '‹' / '＋'）冒充品牌徽标或纯图标按钮；"
                        "请统一替换为圆角双色调 <svg> 或标准开源图标库组件。"
                    ),
                )
            )

        is_rotated_checkmark = "rotate(" in line.lower() and (":after" in line.lower() or "border-bottom" in line.lower())
        if (LEFT_BORDER_STRIPE_RE.search(line) and not is_rotated_checkmark) or LEFT_INSET_SHADOW_STRIPE_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="craft.left-accent-stripe",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到列表选中态或卡片左侧使用单边色块竖条（border-left >= 2px 或 box-shadow: inset Xpx 0，属审美细节建议）；"
                        "在圆角行上易形成月牙弯钩，建议改用 .atelier-active-row 整块均匀微底色与浅柔影托举。"
                    ),
                )
            )

        if FLEX_MARGIN_AUTO_DRIFT_RE.search(line):
            findings.append(
                AuditDiagnostic(
                    rule_id="layout.flex-margin-auto-drift",
                    severity="error",
                    file=display_path,
                    line=idx,
                    message=(
                        "检测到主工作区容器（main / .workspace / .shell）设置四向 margin: auto；"
                        "在 Flex/Grid 壳层中会触发垂直居中漂移，导致不同页面内容增减时软件界面忽上忽下跳动，水平居中请改用 margin: 0 auto。"
                    ),
                )
            )

        if "avatar" not in line.lower():
            neg_mt_px = 0
            css_neg = CSS_NEGATIVE_MARGIN_TOP_RE.search(line)
            if css_neg:
                neg_mt_px = max(neg_mt_px, int(css_neg.group(1)))
            tw_scale = TAILWIND_NEGATIVE_MT_SCALE_RE.search(line)
            if tw_scale:
                neg_mt_px = max(neg_mt_px, int(tw_scale.group(1)) * 4)
            tw_arb = TAILWIND_NEGATIVE_MT_ARB_RE.search(line)
            if tw_arb:
                neg_mt_px = max(neg_mt_px, int(tw_arb.group(1)))
            if neg_mt_px >= 12:
                findings.append(
                    AuditDiagnostic(
                        rule_id="craft.negative-margin-overlap",
                        severity="warning",
                        file=display_path,
                        line=idx,
                        message=(
                            f"检测到较大负向顶边距（-{neg_mt_px}px）强行向上叠压元素；"
                            "在不同视口或字号缩放时极易遮挡上方正文文字，请改用独立 Flex/Grid 轨道或安全内边距布局。"
                        ),
                    )
                )

        for pattern in NEON_GRADIENT_PATTERNS:
            if pattern.search(line):
                findings.append(
                    AuditDiagnostic(
                        rule_id="anti-slop.neon-gradient",
                        severity="error",
                        file=display_path,
                        line=idx,
                        message="检测到高饱和蓝紫/粉紫霓虹渐变或彩色外发光套路；请改用语义中性底色、1px 微边框与单一克制点缀色。",
                    )
                )
                break

        fake_match = FAKE_COPY_RE.search(line)
        if fake_match:
            findings.append(
                AuditDiagnostic(
                    rule_id="anti-slop.fake-copy",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=(
                        f"检测到疑似模板套话或编造指标 '{fake_match.group(0)}'；"
                        "请替换为真实业务语料或明确的语义占位标签。"
                    ),
                )
            )

        magic_values: list[int] = []
        for match in TAILWIND_ARBITRARY_SPACING_RE.finditer(line):
            val = int(match.group(1))
            if _is_off_grid_px(val):
                magic_values.append(val)
        for prop_match in CSS_SPACING_PROP_RE.finditer(line):
            for px_match in PX_TOKEN_RE.finditer(prop_match.group(1)):
                val = int(px_match.group(1))
                if _is_off_grid_px(val):
                    magic_values.append(val)
        if magic_values:
            joined = ", ".join(f"{v}px" for v in sorted(set(magic_values)))
            findings.append(
                AuditDiagnostic(
                    rule_id="token.magic-spacing",
                    severity="warning",
                    file=display_path,
                    line=idx,
                    message=f"检测到脱离 4px/8px 空间标尺的魔法间距（{joined}）；请收敛至标准空间步进令牌。",
                )
            )

        for pattern in PURE_BLACK_BG_PATTERNS:
            if pattern.search(line):
                findings.append(
                    AuditDiagnostic(
                        rule_id="token.raw-pure-black",
                        severity="error",
                        file=display_path,
                        line=idx,
                        message="检测到硬编码纯黑背景（#000000 / bg-black）；暗色模式请改用具备层次感的深中性色令牌（如 #09090B 或 var(--bg-canvas)）。",
                    )
                )
                break

        for pattern in UNSAFE_VIEWPORT_PATTERNS:
            if pattern.search(line) and "dvh" not in line.lower():
                next_line = lines[idx] if idx < len(lines) else ""
                if "dvh" not in next_line.lower():
                    findings.append(
                        AuditDiagnostic(
                            rule_id="platform.viewport-and-a11y",
                            severity="warning",
                            file=display_path,
                            line=idx,
                            message="检测到固定 100vh / h-screen 视口高度；在移动端会导致地址栏收放跳动与底部裁切，请改用 100dvh / min-h-dvh。",
                        )
                    )
                    break

    # 跨行标签可访问性检查
    if file_path.suffix.lower() in {".html", ".jsx", ".tsx", ".vue", ".svelte"}:
        for img_match in IMG_TAG_RE.finditer(cleaned):
            attrs = img_match.group(1)
            if not re.search(r"\balt\s*=", attrs, re.IGNORECASE):
                findings.append(
                    AuditDiagnostic(
                        rule_id="platform.viewport-and-a11y",
                        severity="error",
                        file=display_path,
                        line=_line_of_offset(cleaned, img_match.start()),
                        message="检测到 <img> 标签缺失 alt 属性；有语义图片请补充说明文本，纯装饰图请显式声明 alt=\"\"。",
                    )
                )

        for btn_match in ICON_ONLY_BUTTON_RE.finditer(cleaned):
            attrs = btn_match.group(1)
            if not re.search(r"\b(?:aria-label|aria-labelledby|title)\s*=", attrs, re.IGNORECASE):
                findings.append(
                    AuditDiagnostic(
                        rule_id="platform.viewport-and-a11y",
                        severity="error",
                        file=display_path,
                        line=_line_of_offset(cleaned, btn_match.start()),
                        message="检测到纯图标 <button> 缺失 aria-label 或 title；请补充可访问性标签以便屏幕阅读器与键盘用户识别。",
                    )
                )

        if SIDE_RAIL_RE.search(cleaned):
            wm_match = REDUNDANT_TOPLEFT_WORDMARK_RE.search(cleaned)
            if wm_match:
                findings.append(
                    AuditDiagnostic(
                        rule_id="architecture.redundant-topleft-titlebar",
                        severity="warning",
                        file=display_path,
                        line=_line_of_offset(cleaned, wm_match.start()),
                        message=(
                            "检测到左侧已有导航轨（<aside>）时，顶部栏左上角仍重复堆砌软件名/界面名区块（.wordmark / .header-brand）；"
                            "侧轨顶部徽标与系统窗口栏已承载应用身份，建议精简左上角重复标题块。"
                        ),
                    )
                )

        seen_route_sets: dict[tuple[str, tuple[str, ...]], int] = {}
        for nav_match in NAV_CONTAINER_RE.finditer(cleaned):
            nav_attrs = nav_match.group(2)
            if MOBILE_ONLY_NAV_ATTR_RE.search(nav_attrs):
                continue
            nav_body = nav_match.group(3)
            by_attr: dict[str, list[str]] = {}
            for r_match in NAV_ROUTE_ATTR_RE.finditer(nav_body):
                attr_key = r_match.group(1).lower()
                route_val = r_match.group(2).strip()
                if route_val and route_val not in by_attr.setdefault(attr_key, []):
                    by_attr[attr_key].append(route_val)
            for attr_key, route_list in by_attr.items():
                if len(route_list) < 2:
                    continue
                sig = (attr_key, tuple(sorted(route_list)))
                nav_line = _line_of_offset(cleaned, nav_match.start())
                if sig in seen_route_sets:
                    joined_routes = ", ".join(route_list)
                    findings.append(
                        AuditDiagnostic(
                            rule_id="architecture.duplicate-primary-nav",
                            severity="error",
                            file=display_path,
                            line=nav_line,
                            message=(
                                f"检测到同屏多个导航容器重复绑定了完全相同的一级路由集合（{attr_key}: {joined_routes}）；"
                                "请遵循正交单轨导航原则（左轨切换一级业务模块时，顶部胶囊坞只准用于当前页内二级视图筛选，或只保留单一主导航）。"
                            ),
                        )
                    )
                else:
                    seen_route_sets[sig] = nav_line

    non_empty_lines = sum(1 for ln in lines if ln.strip())
    if (
        non_empty_lines >= 40
        and INTERACTIVE_SURFACE_RE.search(cleaned)
        and not CRAFT_DEPTH_OR_MOTION_RE.search(cleaned)
    ):
        findings.append(
            AuditDiagnostic(
                rule_id="craft.flat-monotony",
                severity="warning",
                file=display_path,
                line=1,
                message=(
                    "检测到完整交互组件缺少微交互过渡或光学层次（无 transition / active 触感反馈与顶光层次令牌），"
                    "容易呈现扁平寡淡的模板感；请结合 assets/atelier-craft.css 注入顶边内高光、双层凹槽或阻尼曲线。"
                ),
            )
        )

    findings.sort(key=lambda item: (item.file, item.line, item.rule_id))
    return findings, True


def _check_exported_token_consumption(
    files: list[tuple[Path, str]],
) -> list[AuditDiagnostic]:
    """检测目录内已导出 tokens.css 却在业务样式/组件中完全未消费核心语义令牌（私有色值架空预设）的情况。"""
    if len(files) < 2:
        return []

    token_entries: list[tuple[Path, str]] = []
    consumer_texts: list[str] = []

    for file_path, display_path in files:
        try:
            raw = file_path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        cleaned = _strip_comments(raw)
        is_token_css = file_path.suffix.lower() == ".css" and (
            file_path.name.lower() in TOKEN_FILE_NAMES
            or bool(EXPORTED_TOKEN_SIGNATURE_RE.search(raw))
        )
        if is_token_css:
            token_entries.append((file_path, display_path))
        elif file_path.suffix.lower() in {
            ".html",
            ".css",
            ".scss",
            ".jsx",
            ".tsx",
            ".vue",
            ".svelte",
        }:
            consumer_texts.append(cleaned)

    if not token_entries or not consumer_texts:
        return []

    used_tokens = set()
    for text in consumer_texts:
        for match in CORE_TOKEN_USAGE_RE.finditer(text):
            used_tokens.add(match.group(0).split("--", 1)[1].strip())

    if len(used_tokens) >= 2:
        return []

    _, token_display = token_entries[0]
    return [
        AuditDiagnostic(
            rule_id="token.unused-export",
            severity="error",
            file=token_display,
            line=1,
            message=(
                f"检测到已导出设计令牌文件 '{token_display}'，但业务样式与组件中未实际消费 "
                "var(--bg-canvas) / var(--accent-primary) / var(--bg-surface) 等核心语义令牌"
                "（疑似在私有样式中另起炉灶硬编码旧色值架空了预设）；请直接使用导出的语义令牌变量。"
            ),
        )
    ]


def _check_scrollbar_polish(
    files: list[tuple[Path, str]],
) -> list[AuditDiagnostic]:
    """检测存在内部滚动容器（overflow: auto/scroll）却未配置任何现代细滚动条美化规则的情况。"""
    first_overflow_hit: tuple[str, int] | None = None

    for file_path, display_path in files:
        try:
            raw = file_path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        cleaned = _strip_comments(raw)
        if CUSTOM_SCROLLBAR_POLISH_RE.search(cleaned):
            return []
        if first_overflow_hit is None:
            for idx, ln in enumerate(cleaned.splitlines(), start=1):
                if SCROLL_OVERFLOW_RE.search(ln):
                    first_overflow_hit = (display_path, idx)
                    break

    if first_overflow_hit is None:
        return []

    hit_file, hit_line = first_overflow_hit
    return [
        AuditDiagnostic(
            rule_id="craft.unstyled-native-scrollbar",
            severity="warning",
            file=hit_file,
            line=hit_line,
            message=(
                "检测到内部滚动容器（overflow: auto/scroll）未配置现代细滚动条样式，"
                "在 Windows 桌面端会暴露出粗灰系统原生滚动条破坏无框卡片质感；"
                "请挂载 .atelier-thin-scroll 或配置 scrollbar-width: thin 与 ::-webkit-scrollbar。"
            ),
        )
    ]


def _check_native_checkbox_radio_reset(
    files: list[tuple[Path, str]],
) -> list[AuditDiagnostic]:
    """检测使用了 <input type='checkbox|radio'> 却未通过 appearance: none / .atelier-check / 组件封装接管原生系统方框外观的情况。"""
    first_input_hit: tuple[str, int] | None = None

    for file_path, display_path in files:
        try:
            raw = file_path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        cleaned = _strip_comments(raw)
        if CUSTOM_CHECK_RESET_RE.search(cleaned):
            return []
        if first_input_hit is None:
            for idx, ln in enumerate(cleaned.splitlines(), start=1):
                if CHECKBOX_OR_RADIO_INPUT_RE.search(ln):
                    first_input_hit = (display_path, idx)
                    break

    if first_input_hit is None:
        return []

    hit_file, hit_line = first_input_hit
    return [
        AuditDiagnostic(
            rule_id="craft.raw-native-control",
            severity="warning",
            file=hit_file,
            line=hit_line,
            message=(
                "检测到直接使用浏览器原生外观的 checkbox / radio 控件（功能可用，属高定视觉一致性建议；默认框在桌面端呈直角灰框）；"
                "高定界面建议使用 .atelier-check（appearance: none 自绘圆角勾选框）或开源组件库 Checkbox/Switch 组件。"
            ),
        )
    ]


def _check_vector_icons_and_shell_stability(
    files: list[tuple[Path, str]],
) -> list[AuditDiagnostic]:
    """检测：① 60px 窄胶囊图标侧轨（.atelier-pill-rail）删光矢量图标退化为纯文字（正常纯文字 <nav> 导航完全合法不拦截）；② 复选框 <label> 缺失 inline-flex 中轴对齐；③ 桌面侧轨壳层未锁定恒定视口高度。"""
    diagnostics: list[AuditDiagnostic] = []
    has_side_rail = False
    pill_rail_without_svg: tuple[str, int] | None = None
    unaligned_label_hit: tuple[str, int] | None = None
    has_global_label_flex = False
    has_desktop_fixed_height = False
    shell_min_height_hit: tuple[str, int] | None = None

    for file_path, display_path in files:
        try:
            raw = file_path.read_text(encoding="utf-8-sig")
        except (UnicodeDecodeError, OSError):
            continue
        cleaned = _strip_comments(raw)
        ext = file_path.suffix.lower()

        if LABEL_FLEX_ALIGN_CSS_RE.search(cleaned):
            has_global_label_flex = True
        if DESKTOP_FIXED_HEIGHT_RE.search(cleaned):
            has_desktop_fixed_height = True

        if ext in {".html", ".jsx", ".tsx", ".vue", ".svelte"}:
            if SIDE_RAIL_RE.search(cleaned) or re.search(r"\b(?:atelier-pill-rail|pill-rail|rail)\b", cleaned):
                has_side_rail = True
            for rail_m in PILL_RAIL_BLOCK_RE.finditer(cleaned):
                rail_body = rail_m.group(2)
                if "<button" in rail_body.lower() and not VECTOR_ICON_PRESENCE_RE.search(rail_body):
                    if pill_rail_without_svg is None:
                        pill_rail_without_svg = (display_path, _line_of_offset(cleaned, rail_m.start()))

        if unaligned_label_hit is None:
            for lbl_m in INLINE_CHECK_LABEL_RE.finditer(cleaned):
                lbl_attrs = lbl_m.group(1)
                if not re.search(r"\b(?:atelier-check-label|inline-flex|flex)\b", lbl_attrs, re.IGNORECASE):
                    unaligned_label_hit = (display_path, _line_of_offset(cleaned, lbl_m.start()))
                    break

        if ext in {".css", ".scss", ".html"} and shell_min_height_hit is None:
            pre_media = cleaned.split("@media", 1)[0]
            mh_m = SHELL_MIN_HEIGHT_100DVH_RE.search(pre_media)
            if mh_m:
                shell_min_height_hit = (display_path, _line_of_offset(pre_media, mh_m.start()))

    if pill_rail_without_svg is not None:
        diagnostics.append(
            AuditDiagnostic(
                rule_id="craft.missing-vector-icons",
                severity="warning",
                file=pill_rail_without_svg[0],
                line=pill_rail_without_svg[1],
                message=(
                    "检测到 60px 窄胶囊图标侧轨（.atelier-pill-rail / .rail）内缺失矢量图标；"
                    "窄胶囊图标轨建议配备光学圆角/双色调 <svg> 或开源图标组件（普通文字导航栏不受此限）。"
                ),
            )
        )

    if unaligned_label_hit is not None and not has_global_label_flex:
        diagnostics.append(
            AuditDiagnostic(
                rule_id="craft.unaligned-check-label",
                severity="warning",
                file=unaligned_label_hit[0],
                line=unaligned_label_hit[1],
                message=(
                    "检测到 <label> 内复选框与文字混排但未设置 inline-flex + align-items: center，会导致复选框偏上、中文文字下沉错位；"
                    "请为 <label> 添加 class='atelier-check-label'（display: inline-flex; align-items: center; gap: 8px）。"
                ),
            )
        )

    if has_side_rail and shell_min_height_hit is not None and not has_desktop_fixed_height:
        diagnostics.append(
            AuditDiagnostic(
                rule_id="layout.unlocked-desktop-shell",
                severity="warning",
                file=shell_min_height_hit[0],
                line=shell_min_height_hit[1],
                message=(
                    "检测到桌面侧轨应用外层仅设置了 min-height: 100dvh 而未刚性锁定桌面视口高度（height: 100dvh + overflow: hidden），"
                    "会导致切换页面或列表项增减时整个软件外框与侧边栏忽长忽短；请在外层挂载 .atelier-desktop-shell 并仅在卡片内部滚动。"
                ),
            )
        )

    return diagnostics


def _collect_targets(target: Path, excludes: set[str]) -> tuple[list[tuple[Path, str]], list[AuditDiagnostic]]:
    if target.is_file():
        if target.suffix.lower() not in SUPPORTED_EXTENSIONS:
            supported_str = ", ".join(sorted(SUPPORTED_EXTENSIONS))
            return (
                [],
                [
                    AuditDiagnostic(
                        rule_id="audit.unsupported-file",
                        severity="error",
                        file=target.name,
                        line=1,
                        message=(
                            f"不支持直接审计非 UI 源码文件 '{target.name}'（扩展名 '{target.suffix or '<无>'}' 不受支持）；"
                            f"仅支持：{supported_str}。"
                        ),
                    )
                ],
            )
        return [(target, target.name)], []

    collected: list[tuple[Path, str]] = []
    for path in sorted(target.rglob("*")):
        lower_name = path.name.lower()
        if (
            not path.is_file()
            or path.suffix.lower() not in SUPPORTED_EXTENSIONS
            or lower_name.endswith(SKIP_FILE_SUFFIXES)
        ):
            continue
        rel_parts = path.relative_to(target).parts
        if any(part in excludes for part in rel_parts):
            continue
        collected.append((path, path.relative_to(target).as_posix()))
    return collected, []


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="扫描前端、桌面与移动端 UI 代码中的 AI 味反模式、魔法间距与跨端可访问性隐患"
    )
    parser.add_argument("target_path", help="待扫描的 UI 文件或目录路径")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="严格模式：存在 warning 级别诊断时同样判定为未通过（退出码 1）",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="以结构化 JSON 输出完整 AuditReport",
    )
    parser.add_argument(
        "--mode",
        choices=("production", "prototype"),
        default="production",
        help="审计模式：production（默认，正式生产界面零元免责标语）| prototype（外部独立沙盒原型，允许如实提示未连真实打印/支付设备）",
    )
    parser.add_argument(
        "--allow-native-controls",
        action="store_true",
        help="允许在移动端原生选择器或高无障碍优先表单场景中保留原生 <select> / 表单控件",
    )
    parser.add_argument(
        "--exclude",
        default="",
        help="额外跳过的目录名称列表（逗号分隔）",
    )
    return parser


def _configure_utf8_stdio() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            try:
                stream.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError, OSError):
                pass


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    target = Path(args.target_path)
    if not target.exists():
        print(f"错误：目标路径不存在 '{args.target_path}'", file=sys.stderr)
        return 2

    excludes = set(DEFAULT_EXCLUDES)
    if args.exclude.strip():
        excludes.update(part.strip() for part in args.exclude.split(",") if part.strip())

    files, target_diagnostics = _collect_targets(target, excludes)
    all_diagnostics: list[AuditDiagnostic] = list(target_diagnostics)
    readable_files: list[tuple[Path, str]] = []
    unreadable_count = 0

    if not files and not target_diagnostics:
        all_diagnostics.append(
            AuditDiagnostic(
                rule_id="audit.no-scannable-files",
                severity="error",
                file=target.as_posix(),
                line=1,
                message=(
                    "目标路径下未找到任何可扫描的 UI 源码文件"
                    "（支持 .html/.css/.scss/.js/.mjs/.jsx/.tsx/.vue/.svelte/.dart/.wxml/.wxss）；"
                    "空目录或无匹配源码目录不能判定为审计通过。"
                ),
            )
        )
    elif files:
        for file_path, display_path in files:
            diags, was_readable = scan_file(
                file_path,
                display_path,
                mode=args.mode,
                allow_native_controls=args.allow_native_controls,
            )
            all_diagnostics.extend(diags)
            if was_readable:
                readable_files.append((file_path, display_path))
            else:
                unreadable_count += 1

        if readable_files:
            all_diagnostics.extend(_check_exported_token_consumption(readable_files))
            all_diagnostics.extend(_check_scrollbar_polish(readable_files))
            if not args.allow_native_controls:
                all_diagnostics.extend(_check_native_checkbox_radio_reset(readable_files))
            all_diagnostics.extend(_check_vector_icons_and_shell_stability(readable_files))

    all_diagnostics.sort(key=lambda item: (item.file, item.line, item.rule_id))

    errors = sum(1 for d in all_diagnostics if d.severity == "error")
    warnings = sum(1 for d in all_diagnostics if d.severity == "warning")
    by_rule: dict[str, int] = {}
    for d in all_diagnostics:
        by_rule[d.rule_id] = by_rule.get(d.rule_id, 0) + 1

    scanned_count = len(readable_files)
    passed = scanned_count > 0 and unreadable_count == 0 and errors == 0 and (not args.strict or warnings == 0)
    report = {
        "target": target.as_posix(),
        "mode": args.mode,
        "passed": passed,
        "strict": args.strict,
        "note": "静态代码基线通过不等同于视觉层级与真实交互无缺陷，仍须完成目标视口渲染与键盘可达性核验。",
        "summary": {
            "scanned_files": scanned_count,
            "candidate_files": len(files),
            "unreadable_files": unreadable_count,
            "errors": errors,
            "warnings": warnings,
            "by_rule": by_rule,
        },
        "diagnostics": [asdict(d) for d in all_diagnostics],
    }

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for d in all_diagnostics:
            print(f"[{d.severity.upper()}] {d.rule_id} {d.file}:{d.line} - {d.message}")
        status = "PASS" if passed else "FAIL"
        print(
            f"{status}：成功读取并扫描 {scanned_count} 个文件（读取失败 {unreadable_count} 个），检出 {errors} 个错误、{warnings} 个警告"
        )

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
