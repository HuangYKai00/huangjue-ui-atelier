# Huangjue UI Atelier

[简体中文](./README.md) · English

A **UI/UX design and frontend engineering skill** (`v2.6.0`) for AI coding agents, built with a strong focus on **CJK/Latin mixed-typography desktop software and mobile applications**. It grounds projects in an explicit `DESIGN.md` contract, routes product requirements to orthogonal presets and CSS surface modules, exports WCAG 2.2 AA-calibrated tokens, and runs deterministic static checks before delivery.

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="Huangjue UI Atelier blueprint preview: single orthogonal navigation rail, equal-height two-column five-block Bento workspace, and separated dark action card using the frosted-airy preset and Module B.">
</p>

## Deterministic Blueprint Routing

Given a product prompt such as **"3-pane AI notes and task workbench for desktop"**, the zero-dependency router locks a single preset (`frosted-airy`), slices only the matching CSS surface module (`Module B`), recommends compatible open-source UI/Icon libraries, and points the agent to the minimum required reference sections.

<details>
<summary>Reproduce locally (Python 3.10+ standard library only)</summary>

```bash
python huangjue-ui-atelier/scripts/resolve_blueprint.py --query "3-pane AI notes and task workbench desktop" --json
```

</details>

## Quick Start

Install into your project or global agent skill directory (requires Node.js 22.20+ for the `skills` CLI, Python 3.10+ for built-in scripts):

```bash
npx skills add HuangYKai00/huangjue-ui-atelier --skill huangjue-ui-atelier
```

Example prompt:

> Use `huangjue-ui-atelier` to initialize a desktop design contract for a 3-pane AI notes workbench. Resolve the blueprint and preset first, then output `DESIGN.md` and CSS design tokens.

## Core Strengths

- **Desktop & Mobile Physical Ergonomics (CJK-First)**: Explicit line-height, `tabular-nums`, `text-wrap: balance`, locked `100dvh` desktop app shells, keyboard focus/shortcut discipline, and `≥ 44pt` zero-hover mobile touch ergonomics.
- **Code-as-Router & WCAG 2.2 AA Token Export**: 13 domain blueprints (with full-word ASCII boundary matching and unlocked open baselines for unmatched queries) mapped to 8 orthogonal presets (`precision-tool`, `frosted-airy`, `tactile-control`, `dense-cockpit`, `immersive-void`, `editorial-narrative`, `industrial-hud`, `retro-nostalgic`) across `css`, `tailwind`, `json`, and `client` (Flutter / React Native) targets—all 16 light/dark button, primary, secondary, and `text-muted` pairs verified `≥ 4.5:1` across all surfaces.
- **End-to-End Multi-View Cohesion**: Covers multi-page state machines, master-detail linkage, progressive disclosure, and open-source UI/Icon library selection (`shadcn/ui`, `HeroUI`, `PrimeVue/PrimeReact`, `daisyUI`, `Heroicons`, `Phosphor`, `Lucide`, `Tabler`, `Fluent`, `Iconify`).
- **Severity-Tiered Static Audit**: `audit_ui_code.py` separates true usability/accessibility/file-integrity errors (`error`) from aesthetic craft preferences (`warning`, enforced under `--strict`), distinguishes `--mode production` (allowing real runtime device states like `"Printer disconnected"` while blocking meta-demo disclaimers) from `--mode prototype`, exempts multiline chat/body emojis and normal text-only `<nav>` bars, and rejects empty, undecodable, or unsupported target files.

## Same-Model Codex A/B Showcase (`1440 × 900` Live Browser Test)

Both apps below were generated independently by the **exact same Codex model (`gpt-6.3-astra`, `effort=ultra`)** from the **exact same enterprise compliance repository prompt** (12 records across 3 categories, 4/page pagination, search & empty-state reset, cross-page persistent selection, real UTF-8 BOM CSV export, and `Tab` / `Esc` keyboard control):

| Without Skill (`without-skill`) | With `huangjue-ui-atelier` (`with-skill`) |
| --- | --- |
| ![Without Skill Overview](./evals/showcase/screenshots/without-skill-overview.png) | ![With Skill Overview](./evals/showcase/screenshots/with-skill-overview.png) |
| ![Without Skill Modal Interaction](./evals/showcase/screenshots/without-skill-interaction.png) | ![With Skill Master-Detail & Cross-Page Selection](./evals/showcase/screenshots/with-skill-interaction.png) |

- **Live Browser Verification**: Both pass all 4 user journeys (filtering/reset, cross-page checkbox persistence, byte-verified UTF-8 BOM CSV download, `Tab`/`Esc` keyboard navigation). With the skill enabled, the model replaces the ~30%-height decorative hero banner and table-blocking modal with a `100dvh` locked workbench, orthogonal navigation, a **live non-blocking right-hand inspector**, List/Grid toggle, and explicit off-page selection counts (`3 selected · 1 on other pages`), while raising minimum computed DOM text contrast from **`3.74:1` (4 WCAG failures)** to **`5.39:1` (0 failures across all 77 text nodes)** and passing `audit_ui_code.py --strict` with **0 errors and 0 warnings**. See [`evals/README.md`](./evals/README.md) to reproduce.

## Five Modes

| Mode | When to Use | Deliverable |
| --- | --- | --- |
| `init` | Establish a project-wide design system | `DESIGN.md` + exported design tokens |
| `build` | Implement a new desktop, mobile, or web view | Two-pass UI implementation verified against baseline checks |
| `steer` | Tune density, contrast, polish, or touch fit on existing UI | Non-destructive visual refinement (`quieter` / `bolder` / `polish` / `compact` / `touch-fit`) |
| `reconstruct` | Transfer style or reconstruct from a reference screenshot | Style-transferred or 1:1 reconstructed view |
| `audit` | Inspect UI code for layout, token, or accessibility defects | Structured severity report (`--json` / `--strict`) |

## Documentation & Benchmarks

- [Full CLI & Skill Reference (Chinese)](huangjue-ui-atelier/README.md) · [SKILL.md](huangjue-ui-atelier/SKILL.md)
- [3-Case Reproducible A/B Benchmark Suite](evals/README.md)
- [MIT License](LICENSE)
