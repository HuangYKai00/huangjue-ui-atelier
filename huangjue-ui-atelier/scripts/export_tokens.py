#!/usr/bin/env python3
"""导出 Huangjue UI Atelier 八大正交审美预设与多平台设计令牌（v2.6.0）。

仅依赖 Python 3.10+ 标准库，支持根据具体产品语境导出 CSS Custom Properties、Tailwind 主题配置、
结构化 JSON 令牌及跨平台客户端（Flutter / React Native）主题常量。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HEX_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

OPTIONAL_PASTEL_SURFACES: dict[str, dict[str, str]] = {
    "mint": {"bg": "#DCF5EA", "ink": "#134E3A", "badge": "#2E9E66"},
    "apricot": {"bg": "#FCECD8", "ink": "#6E3F12", "badge": "#E5882E"},
    "sky": {"bg": "#DCEBFE", "ink": "#1A4378", "badge": "#3178DF"},
    "lavender": {"bg": "#EAE5FE", "ink": "#372675", "badge": "#6E56CF"},
    "blush": {"bg": "#FFE4EC", "ink": "#7A243C", "badge": "#E54D78"},
}

PRESETS: dict[str, dict[str, Any]] = {
    "precision-tool": {
        "id": "precision-tool",
        "name": "克制精密工具",
        "recommended_targets": ["desktop", "hybrid", "web"],
        "summary": "面向桌面生产力客户端、AI 协作工具与通用 SaaS 的外框内岛层次、顶光微边与单一精准焦点体系",
        "atmosphere": {"density": 7, "variance": 3, "motion": 5},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "8px",
            "radius_md": "12px",
            "radius_lg": "18px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Geist', 'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', 'Microsoft YaHei UI', sans-serif",
            "font_mono": "'Geist Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace",
            "font_display": "'Geist', 'Inter', -apple-system, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "weights": [400, 500, 600],
            "cjk_body_line_height": 1.6,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#F5F6F8",
            "bg_surface": "#FFFFFF",
            "bg_elevated": "#EFF1F5",
            "text_primary": "#111318",
            "text_secondary": "#434956",
            "text_muted": "#636A78",
            "border_subtle": "#ECEEF3",
            "border_strong": "#D8DCE6",
            "accent_primary": "#2563EB",
            "accent_foreground": "#FFFFFF",
            "success": "#16A34A",
            "warning": "#D97706",
            "danger": "#E11D48",
        },
        "palette_dark": {
            "bg_canvas": "#090A0E",
            "bg_surface": "#111319",
            "bg_elevated": "#181B23",
            "text_primary": "#F4F5F8",
            "text_secondary": "#B0B6C3",
            "text_muted": "#8890A0",
            "border_subtle": "#20242E",
            "border_strong": "#323846",
            "accent_primary": "#7C8AF7",
            "accent_foreground": "#090B14",
            "success": "#34D399",
            "warning": "#FBBF24",
            "danger": "#FB7185",
        },
    },
    "frosted-airy": {
        "id": "frosted-airy",
        "name": "无框空气感 Bento、悬浮胶囊与柔和玻璃",
        "recommended_targets": ["desktop", "mobile", "hybrid", "web"],
        "summary": "主力现代桌面与移动预设：97% 清透珍珠薄荷雾底、24px 无边框大圆角白卡、悬浮胶囊导航轨、活力青柠/温和微染色块与透明感数据体系",
        "atmosphere": {"density": 5, "variance": 6, "motion": 6},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "12px",
            "radius_md": "16px",
            "radius_lg": "24px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', 'Microsoft YaHei UI', sans-serif",
            "font_mono": "'JetBrains Mono', ui-monospace, SFMono-Regular, monospace",
            "font_display": "'Plus Jakarta Sans', -apple-system, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "weights": [400, 500, 600],
            "cjk_body_line_height": 1.7,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#F4F6F4",
            "bg_surface": "#FFFFFF",
            "bg_elevated": "#F6F7F9",
            "anchor_surface": "#161920",
            "anchor_foreground": "#F8FAFC",
            "text_primary": "#111418",
            "text_secondary": "#464E59",
            "text_muted": "#626B78",
            "border_subtle": "#EFF1F4",
            "border_strong": "#DFE3EA",
            "accent_primary": "#15803D",
            "accent_foreground": "#FFFFFF",
            "success": "#15803D",
            "warning": "#EA580C",
            "danger": "#E11D48",
        },
        "palette_dark": {
            "bg_canvas": "#0E1116",
            "bg_surface": "#171B23",
            "bg_elevated": "#202632",
            "anchor_surface": "#262B38",
            "anchor_foreground": "#F8FAFC",
            "text_primary": "#F3F5F8",
            "text_secondary": "#B5BDCB",
            "text_muted": "#8D96A6",
            "border_subtle": "#232936",
            "border_strong": "#333B4B",
            "accent_primary": "#4CC38A",
            "accent_foreground": "#082416",
            "success": "#4ADE80",
            "warning": "#FBBF24",
            "danger": "#FB7185",
        },
    },
    "tactile-control": {
        "id": "tactile-control",
        "name": "微立体物理触感",
        "recommended_targets": ["mobile", "desktop", "hybrid"],
        "summary": "面向智能硬件中控、音频/影像参数调节与独立实用工具的明暗双态软雕塑微立体键帽与刻度仪表体系",
        "atmosphere": {"density": 4, "variance": 5, "motion": 6},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "12px",
            "radius_md": "16px",
            "radius_lg": "26px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "font_mono": "'JetBrains Mono', ui-monospace, SFMono-Regular, monospace",
            "font_display": "'Plus Jakarta Sans', -apple-system, 'PingFang SC', sans-serif",
            "weights": [400, 500, 600],
            "cjk_body_line_height": 1.65,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#E2EEF9",
            "bg_surface": "#EDF5FC",
            "bg_elevated": "#F7FBFF",
            "text_primary": "#101824",
            "text_secondary": "#3A4E63",
            "text_muted": "#53687E",
            "border_subtle": "#D4E4F3",
            "border_strong": "#C2D7EC",
            "accent_primary": "#0B6BCB",
            "accent_foreground": "#FFFFFF",
            "success": "#15803D",
            "warning": "#EA7A26",
            "danger": "#E04646",
        },
        "palette_dark": {
            "bg_canvas": "#0E141D",
            "bg_surface": "#151D28",
            "bg_elevated": "#1D2736",
            "text_primary": "#F4F8FC",
            "text_secondary": "#B1C2D4",
            "text_muted": "#889BB0",
            "border_subtle": "#202C3D",
            "border_strong": "#2A394D",
            "accent_primary": "#4DA6FF",
            "accent_foreground": "#081422",
            "success": "#34D399",
            "warning": "#F59E0B",
            "danger": "#F87171",
        },
    },
    "dense-cockpit": {
        "id": "dense-cockpit",
        "name": "高密度专业工作台",
        "recommended_targets": ["desktop", "web"],
        "summary": "面向多面板专业桌面软件、监控终端与复杂 B 端后台的紧凑网格、通高细线分割与等宽数据对齐体系",
        "atmosphere": {"density": 9, "variance": 3, "motion": 3},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "4px",
            "radius_md": "6px",
            "radius_lg": "8px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei UI', sans-serif",
            "font_mono": "'JetBrains Mono', 'Geist Mono', Consolas, monospace",
            "font_display": "'Inter', -apple-system, 'PingFang SC', 'Microsoft YaHei UI', sans-serif",
            "weights": [400, 500, 600],
            "cjk_body_line_height": 1.5,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#EEF1F5",
            "bg_surface": "#F8FAFC",
            "bg_elevated": "#FFFFFF",
            "text_primary": "#0F172A",
            "text_secondary": "#334155",
            "text_muted": "#56657A",
            "border_subtle": "#E2E8F0",
            "border_strong": "#CBD5E1",
            "accent_primary": "#0369A1",
            "accent_foreground": "#FFFFFF",
            "success": "#15803D",
            "warning": "#B45309",
            "danger": "#BE123C",
        },
        "palette_dark": {
            "bg_canvas": "#090B0F",
            "bg_surface": "#11151C",
            "bg_elevated": "#191E28",
            "text_primary": "#E2E8F0",
            "text_secondary": "#B0BEC5",
            "text_muted": "#8695A8",
            "border_subtle": "#1E2430",
            "border_strong": "#2E3748",
            "accent_primary": "#38BDF8",
            "accent_foreground": "#062436",
            "success": "#4ADE80",
            "warning": "#FBBF24",
            "danger": "#FB7185",
        },
    },
    "immersive-void": {
        "id": "immersive-void",
        "name": "深色沉浸微光与抽象几何",
        "recommended_targets": ["mobile", "desktop", "web"],
        "summary": "面向 AI 原生软件、个人成长/习惯追踪、游戏与个性化工具的深空暗底、克制暗紫星云微光与高清晰任务层级体系",
        "atmosphere": {"density": 4, "variance": 7, "motion": 6},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "10px",
            "radius_md": "16px",
            "radius_lg": "22px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Plus Jakarta Sans', 'Geist', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "font_mono": "'JetBrains Mono', ui-monospace, SFMono-Regular, monospace",
            "font_display": "'Plus Jakarta Sans', -apple-system, 'PingFang SC', sans-serif",
            "weights": [400, 500, 600],
            "cjk_body_line_height": 1.65,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#F6F5FA",
            "bg_surface": "#FFFFFF",
            "bg_elevated": "#ECEAF6",
            "text_primary": "#161422",
            "text_secondary": "#48435C",
            "text_muted": "#66607B",
            "border_subtle": "#E4E1F0",
            "border_strong": "#CCC7E0",
            "accent_primary": "#6D4AFF",
            "accent_foreground": "#FFFFFF",
            "success": "#16A34A",
            "warning": "#D97706",
            "danger": "#E11D48",
        },
        "palette_dark": {
            "bg_canvas": "#09080E",
            "bg_surface": "#13111C",
            "bg_elevated": "#1C1929",
            "text_primary": "#F5F4FA",
            "text_secondary": "#B8B3CC",
            "text_muted": "#8E88A6",
            "border_subtle": "#231F33",
            "border_strong": "#36304F",
            "accent_primary": "#9D84FF",
            "accent_foreground": "#100B24",
            "success": "#34D399",
            "warning": "#FBBF24",
            "danger": "#FB7185",
        },
    },
    "editorial-narrative": {
        "id": "editorial-narrative",
        "name": "杂志编辑与品牌叙事",
        "recommended_targets": ["web", "desktop", "mobile"],
        "summary": "面向品牌官网、产品发布落地页与深度内容阅读的暖调纸感、强字阶张力与非对称留白体系",
        "atmosphere": {"density": 3, "variance": 8, "motion": 5},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "4px",
            "radius_md": "8px",
            "radius_lg": "12px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Plus Jakarta Sans', -apple-system, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "font_mono": "'JetBrains Mono', ui-monospace, monospace",
            "font_display": "'Instrument Serif', 'Fraunces', 'Source Han Serif SC', 'Songti SC', serif",
            "weights": [400, 500, 700],
            "cjk_body_line_height": 1.78,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#FAF8F5",
            "bg_surface": "#F3EFEA",
            "bg_elevated": "#FFFFFF",
            "text_primary": "#1C1917",
            "text_secondary": "#44403C",
            "text_muted": "#635D57",
            "border_subtle": "#E7E2DA",
            "border_strong": "#D6CFC4",
            "accent_primary": "#C2410C",
            "accent_foreground": "#FFFFFF",
            "success": "#15803D",
            "warning": "#B45309",
            "danger": "#B91C1C",
        },
        "palette_dark": {
            "bg_canvas": "#121110",
            "bg_surface": "#1C1917",
            "bg_elevated": "#262320",
            "text_primary": "#F5F5F4",
            "text_secondary": "#BFB9B3",
            "text_muted": "#968F88",
            "border_subtle": "#292524",
            "border_strong": "#44403C",
            "accent_primary": "#F97316",
            "accent_foreground": "#180B04",
            "success": "#22C55E",
            "warning": "#F59E0B",
            "danger": "#EF4444",
        },
    },
    "industrial-hud": {
        "id": "industrial-hud",
        "name": "工业未来主义与软硬一体设备 HUD",
        "recommended_targets": ["desktop", "mobile", "hybrid"],
        "summary": "面向 AI 智能硬件内嵌屏幕、车载穿戴、3D 硬件配套控制台的无界深曜石底、钛灰刻度与工业安全橙体系",
        "atmosphere": {"density": 7, "variance": 6, "motion": 5},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "4px",
            "radius_md": "8px",
            "radius_lg": "14px",
            "border_width": "1px",
        },
        "typography": {
            "font_sans": "'Geist', 'Inter', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'HarmonyOS Sans SC', sans-serif",
            "font_mono": "'JetBrains Mono', 'Geist Mono', ui-monospace, SFMono-Regular, Consolas, monospace",
            "font_display": "'Geist', 'Inter', -apple-system, 'PingFang SC', sans-serif",
            "weights": [400, 500, 700],
            "cjk_body_line_height": 1.55,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#E6E8EC",
            "bg_surface": "#F2F4F7",
            "bg_elevated": "#FFFFFF",
            "text_primary": "#111317",
            "text_secondary": "#3B424E",
            "text_muted": "#565F6E",
            "border_subtle": "#D0D5DD",
            "border_strong": "#98A2B3",
            "accent_primary": "#C93B00",
            "accent_foreground": "#FFFFFF",
            "success": "#059669",
            "warning": "#D97706",
            "danger": "#E11D48",
        },
        "palette_dark": {
            "bg_canvas": "#050608",
            "bg_surface": "#0E1116",
            "bg_elevated": "#171C24",
            "text_primary": "#F4F6F9",
            "text_secondary": "#AEB6C4",
            "text_muted": "#828B99",
            "border_subtle": "#1C222D",
            "border_strong": "#2E3747",
            "accent_primary": "#FF6A1A",
            "accent_foreground": "#140700",
            "success": "#00E676",
            "warning": "#FFB300",
            "danger": "#FF3D57",
        },
    },
    "retro-nostalgic": {
        "id": "retro-nostalgic",
        "name": "80s 复古数字桌面与怀旧系统",
        "recommended_targets": ["desktop", "web", "mobile"],
        "summary": "面向 80s/90s 怀旧桌面重构、独立合成器/创意工具与复古互动专题的米灰横纹窗口、零模糊硬像素投影与琥珀荧光 CRT 体系",
        "atmosphere": {"density": 6, "variance": 8, "motion": 4},
        "geometry": {
            "spacing_unit": "4px",
            "radius_sm": "0px",
            "radius_md": "0px",
            "radius_lg": "2px",
            "border_width": "2px",
        },
        "typography": {
            "font_sans": "'JetBrains Mono', 'Geist Mono', 'IBM Plex Mono', Consolas, 'PingFang SC', 'Microsoft YaHei UI', monospace",
            "font_mono": "'JetBrains Mono', 'Geist Mono', ui-monospace, Consolas, monospace",
            "font_display": "'JetBrains Mono', 'IBM Plex Mono', Consolas, 'PingFang SC', monospace",
            "weights": [400, 500, 700],
            "cjk_body_line_height": 1.6,
            "tabular_nums": True,
        },
        "palette_light": {
            "bg_canvas": "#D8D0C0",
            "bg_surface": "#F5F0E3",
            "bg_elevated": "#FCF9F0",
            "text_primary": "#1A1917",
            "text_secondary": "#3D3932",
            "text_muted": "#59544A",
            "border_subtle": "#B8B09E",
            "border_strong": "#1A1917",
            "accent_primary": "#2B5B84",
            "accent_foreground": "#FFFFFF",
            "success": "#2E6F40",
            "warning": "#C86D1F",
            "danger": "#B83227",
        },
        "palette_dark": {
            "bg_canvas": "#12110E",
            "bg_surface": "#1B1914",
            "bg_elevated": "#24211A",
            "text_primary": "#FFB000",
            "text_secondary": "#E09B00",
            "text_muted": "#B87F00",
            "border_subtle": "#4D3800",
            "border_strong": "#FFB000",
            "accent_primary": "#FFB000",
            "accent_foreground": "#12110E",
            "success": "#33FF66",
            "warning": "#FFD166",
            "danger": "#FF595E",
        },
    },
}

PRESET_ALIASES: dict[str, str] = {
    "fluid-consumer": "frosted-airy",
    "frosted-bento": "frosted-airy",
    "airy-pastel-mobile": "frosted-airy",
    "emotional-glass": "frosted-airy",
    "tactile-neumorph": "tactile-control",
    "obsidian-cockpit": "dense-cockpit",
    "retro-80s": "retro-nostalgic",
}


def _relative_luminance(hex_color: str) -> float:
    raw = hex_color.lstrip("#")
    rgb = [int(raw[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    channels = [
        c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb
    ]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def _contrast_ratio(hex_a: str, hex_b: str) -> float:
    lum_a = _relative_luminance(hex_a)
    lum_b = _relative_luminance(hex_b)
    lighter, darker = max(lum_a, lum_b), min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


def _pick_foreground(hex_color: str) -> str:
    white_cr = _contrast_ratio(hex_color, "#FFFFFF")
    dark_cr = _contrast_ratio(hex_color, "#050608")
    return "#FFFFFF" if white_cr >= dark_cr else "#050608"


def _resolve_preset_key(raw_key: str) -> str | None:
    if raw_key in PRESETS:
        return raw_key
    return PRESET_ALIASES.get(raw_key)


def _resolve_preset(preset_id: str, accent: str | None) -> dict[str, Any]:
    canonical = _resolve_preset_key(preset_id)
    if canonical is None:
        raise KeyError(preset_id)
    base = json.loads(json.dumps(PRESETS[canonical]))
    if accent is not None:
        normalized = accent.strip().upper()
        if not HEX_COLOR_RE.fullmatch(normalized):
            raise ValueError(f"非法十六进制色值 '{accent}'，请使用 #RRGGBB 格式（例如 #5E6AD2）。")
        if normalized == "#000000":
            raise ValueError("禁止使用死黑 #000000 作为点缀色，请改用具备层次感的深中性色或品牌色。")
        fg = _pick_foreground(normalized)
        base["palette_light"]["accent_primary"] = normalized
        base["palette_light"]["accent_foreground"] = fg
        base["palette_dark"]["accent_primary"] = normalized
        base["palette_dark"]["accent_foreground"] = fg
    return base


def _kebab(key: str) -> str:
    return key.replace("_", "-")


def _camel(key: str) -> str:
    parts = key.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def _render_css(preset: dict[str, Any]) -> str:
    typo = preset["typography"]
    geom = preset["geometry"]
    lines = [
        f"/* Huangjue UI Atelier Tokens — Preset: {preset['id']} ({preset['name']}) */",
        ":root {",
    ]
    for k, v in preset["palette_light"].items():
        lines.append(f"  --{_kebab(k)}: {v};")
    if preset["id"] == "frosted-airy":
        for pname, pvals in OPTIONAL_PASTEL_SURFACES.items():
            lines.append(f"  --pastel-{pname}-bg: {pvals['bg']};")
            lines.append(f"  --pastel-{pname}-ink: {pvals['ink']};")
        lines.append("  --glass-bar-top: rgba(78, 172, 248, 0.72);")
        lines.append("  --glass-bar-bottom: rgba(126, 218, 194, 0.18);")
        lines.append("  --accent-lime: #A3F53B;")
        lines.append("  --accent-lime-ink: #111418;")
        lines.append("  --accent-coral: #FF5C28;")
    lines.extend(
        [
            f"  --font-sans: {typo['font_sans']};",
            f"  --font-mono: {typo['font_mono']};",
            f"  --font-display: {typo['font_display']};",
            f"  --line-height-cjk: {typo['cjk_body_line_height']};",
            f"  --spacing-unit: {geom['spacing_unit']};",
            f"  --radius-sm: {geom['radius_sm']};",
            f"  --radius-md: {geom['radius_md']};",
            f"  --radius-lg: {geom['radius_lg']};",
            f"  --border-width: {geom['border_width']};",
            "  --accent-subtle: color-mix(in srgb, var(--accent-primary) 12%, transparent);",
            "  --shadow-surface: 0 1px 2px rgba(15, 23, 42, 0.04), 0 10px 26px -8px rgba(15, 23, 42, 0.06), inset 0 1px 0 0 rgba(255, 255, 255, 0.9);",
            "  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);",
            "  --ease-spring: cubic-bezier(0.22, 1.2, 0.36, 1);",
            "}",
            "",
            '.dark, [data-theme="dark"] {',
        ]
    )
    for k, v in preset["palette_dark"].items():
        lines.append(f"  --{_kebab(k)}: {v};")
    lines.extend(
        [
            "  --accent-subtle: color-mix(in srgb, var(--accent-primary) 16%, transparent);",
            "  --shadow-surface: inset 0 1px 0 0 rgba(255, 255, 255, 0.08), 0 0 0 1px rgba(255, 255, 255, 0.055), 0 18px 40px -12px rgba(0, 0, 0, 0.62);",
            "}",
            "",
            ".atelier-numeric {",
            "  font-variant-numeric: tabular-nums;",
            "}",
            "",
        ]
    )
    return "\n".join(lines)


def _render_tailwind(preset: dict[str, Any]) -> str:
    geom = preset["geometry"]
    color_map = {
        _kebab(k): f"var(--{_kebab(k)})" for k in preset["palette_light"]
    }
    config_obj = {
        "theme": {
            "extend": {
                "colors": color_map,
                "borderRadius": {
                    "sm": geom["radius_sm"],
                    "md": geom["radius_md"],
                    "lg": geom["radius_lg"],
                },
                "fontFamily": {
                    "sans": ["var(--font-sans)"],
                    "mono": ["var(--font-mono)"],
                    "display": ["var(--font-display)"],
                },
            }
        }
    }
    body = json.dumps(config_obj, ensure_ascii=False, indent=2)
    return (
        f"// Huangjue UI Atelier Tailwind Theme Extension — Preset: {preset['id']}\n"
        f"export default {body};\n"
    )


def _render_json(preset: dict[str, Any]) -> str:
    color_section: dict[str, Any] = {
        "light": preset["palette_light"],
        "dark": preset["palette_dark"],
    }
    if preset["id"] == "frosted-airy":
        color_section["optional_pastel_surfaces"] = OPTIONAL_PASTEL_SURFACES
    payload = {
        "preset": {
            "id": preset["id"],
            "name": preset["name"],
            "recommended_targets": preset["recommended_targets"],
            "atmosphere": preset["atmosphere"],
        },
        "color": color_section,
        "typography": preset["typography"],
        "geometry": preset["geometry"],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def _flutter_hex(hex_color: str) -> str:
    return "0xFF" + hex_color.lstrip("#").upper()


def _px_number(px_value: str) -> int:
    return int(px_value.replace("px", "").strip())


def _render_client(preset: dict[str, Any]) -> str:
    geom = preset["geometry"]
    typo = preset["typography"]
    lines = [
        f"// Huangjue UI Atelier Cross-Platform Client Tokens — Preset: {preset['id']} ({preset['name']})",
        "// 1) React Native / TypeScript Theme Constants",
        "export const atelierTheme = {",
        "  light: {",
    ]
    for k, v in preset["palette_light"].items():
        lines.append(f"    {_camel(k)}: '{v}',")
    lines.append("  },")
    lines.append("  dark: {")
    for k, v in preset["palette_dark"].items():
        lines.append(f"    {_camel(k)}: '{v}',")
    lines.extend(
        [
            "  },",
            "  geometry: {",
            f"    spacingUnit: {_px_number(geom['spacing_unit'])},",
            f"    radiusSm: {_px_number(geom['radius_sm'])},",
            f"    radiusMd: {_px_number(geom['radius_md'])},",
            f"    radiusLg: {_px_number(geom['radius_lg'])},",
            f"    borderWidth: {_px_number(geom['border_width'])},",
            "  },",
            "  typography: {",
            f"    cjkBodyLineHeightMultiplier: {typo['cjk_body_line_height']},",
            "    fontVariant: ['tabular-nums'],",
            "  },",
            "} as const;",
            "",
            "/* 2) Flutter Dart Palette Constants (copy to lib/theme/atelier_tokens.dart)",
            "import 'dart:ui';",
            "",
            "class AtelierLightPalette {",
        ]
    )
    for k, v in preset["palette_light"].items():
        lines.append(f"  static const Color {_camel(k)} = Color({_flutter_hex(v)});")
    lines.append("}")
    lines.append("")
    lines.append("class AtelierDarkPalette {")
    for k, v in preset["palette_dark"].items():
        lines.append(f"  static const Color {_camel(k)} = Color({_flutter_hex(v)});")
    lines.extend(["}", "*/", ""])
    return "\n".join(lines)


RENDERERS = {
    "css": _render_css,
    "tailwind": _render_tailwind,
    "json": _render_json,
    "client": _render_client,
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="导出 Huangjue UI Atelier 审美预设与跨平台设计令牌"
    )
    parser.add_argument(
        "--preset",
        default="precision-tool",
        help="预设代号：precision-tool | frosted-airy | tactile-control | dense-cockpit | immersive-void | editorial-narrative | industrial-hud | retro-nostalgic",
    )
    parser.add_argument(
        "--format",
        dest="fmt",
        default="css",
        help="导出格式：css | tailwind | json | client",
    )
    parser.add_argument(
        "--accent",
        default=None,
        help="可选品牌点缀色覆盖（格式 #RRGGBB，严禁 #000000）",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="写入目标文件路径（默认输出到标准输出）",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        dest="list_presets",
        help="列出全部内置审美预设及推荐场景",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="以结构化 JSON 输出预设清单或导出结果元数据",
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

    if args.list_presets:
        items = [
            {
                "id": p["id"],
                "name": p["name"],
                "recommended_targets": p["recommended_targets"],
                "atmosphere": p["atmosphere"],
                "summary": p["summary"],
            }
            for p in PRESETS.values()
        ]
        if args.as_json:
            print(json.dumps({"presets": items}, ensure_ascii=False, indent=2))
        else:
            for item in items:
                atm = item["atmosphere"]
                targets = "/".join(item["recommended_targets"])
                print(
                    f"- {item['id']} ({item['name']}) [{targets}] "
                    f"density={atm['density']} variance={atm['variance']} motion={atm['motion']}\n"
                    f"  {item['summary']}"
                )
        return 0

    if _resolve_preset_key(args.preset) is None:
        valid = ", ".join(PRESETS.keys())
        print(f"错误：未知预设 '{args.preset}'。可选预设：{valid}", file=sys.stderr)
        return 2

    if args.fmt not in RENDERERS:
        valid_fmt = ", ".join(RENDERERS.keys())
        print(f"错误：未知导出格式 '{args.fmt}'。可选格式：{valid_fmt}", file=sys.stderr)
        return 2

    try:
        preset = _resolve_preset(args.preset, args.accent)
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2

    rendered = RENDERERS[args.fmt](preset)

    if args.output:
        out_path = Path(args.output)
        try:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(f"错误：无法写入文件 '{out_path}'：{exc}", file=sys.stderr)
            return 1

    if args.as_json:
        envelope = {
            "preset_id": preset["id"],
            "requested_preset": args.preset,
            "preset_name": preset["name"],
            "format": args.fmt,
            "output_path": str(Path(args.output).as_posix()) if args.output else None,
            "atmosphere": preset["atmosphere"],
            "content": rendered,
        }
        print(json.dumps(envelope, ensure_ascii=False, indent=2))
    elif not args.output:
        sys.stdout.write(rendered)
    else:
        print(f"[OK] 已导出 {preset['id']} ({args.fmt}) 令牌至 {args.output}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
