# PH-Composer Brand Usage Guidelines

This document defines how to use the PH-Composer name, Open Floorplan mark, colour palette, and typography across web pages, documentation, and product interfaces.

## 1. The Open Floorplan mark

The PH-Composer mark is an open architectural floorplan formed by three foreground shapes (Espresso wall, Maple wall, and an accent module) framing white negative space:

- **Suite and default SketchUp mark (`mark.svg`)**: green corner module (`#b8d430`). Use for the PH-Composer suite, PH-Composer for SketchUp (the flagship product), web pages, favicons, and shared documentation.
- **Dark-ground variant (`mark-dark.svg`)**: flips the Espresso wall to warm white (`#f6f3ec`) for dark espresso (`#33261d`) footers, hero sections, and dark tabs while retaining Maple (`#d9a66b`) and Green (`#b8d430`).
- **One-colour solid (`mark-mono.svg`, `mark-mono-dark.svg`)**: single flat ink (`#241a13` on light grounds, `#f6f3ec` on dark grounds) with crisp doorway thresholds so the mark reads cleanly at 16 px – 24 px and in single-ink print.
- **Alternate orange product variant (`mark-sketchup.svg`)**: orange corner module (`#f2691e`), retained in the kit for product-differentiated lockups when sibling products ship.
- **Alpha splash illustration (`crane.svg`)**: tower crane holding the lifted block. Retained for alpha empty states and hero artwork while PH-Composer is in alpha.

### Clear space and minimum sizes

- **Clear space**: keep a minimum margin equal to 25% of the mark's width on all four sides, free of text, borders, or other graphics.
- **Minimum sizes**:
  - Mark (`mark.svg`, `mark-mono.svg`): `16 px` digital minimum (`24 px` standard SketchUp toolbar size).
  - Horizontal wordmark lockup: `160 px` wide minimum.
  - Stacked wordmark lockup: `120 px` wide minimum.

### Negative-space ground rule

The mark uses only three foreground inks (Espresso, Maple, and Green/Orange). White/paper lives strictly as negative space inside the floorplan courtyard and doorway thresholds, so the mark stays legible directly on `#ffffff`, `#f6f3ec`, `#f3f3f7`, and `#33261d` (using `mark-dark.svg`) without needing outlines or a tinted frame.

## 2. Colour palette

### Core brand palette

| Name | Hex | Role |
| --- | --- | --- |
| White | `#f6f3ec` | Warm page tint, dark-ground primary ink (`mark-dark`), negative space |
| Maple | `#d9a66b` | Floorplan wall, warm accents |
| Deep maple | `#c68a4e` | Rules, dividers |
| Green | `#b8d430` | Suite corner module, bright brand accent |
| Orange | `#f2691e` | Crane illustration, alternate product corner module |
| Espresso | `#33261d` | Floorplan wall, primary text, dark grounds, in-app structural chrome |
| Mono ink | `#241a13` | Single-ink print and solid monochrome lockups |

### Accessible orange for text and buttons

Do not put dark text on orange or white text on `#f2691e` at button size.

| Role | Foreground | Background |
| --- | --- | --- |
| Primary web button | `#ffffff` | `#c8500e` (hover `#ad440b`) |
| Orange text / product label on light ground | `#b84a0c` | `#ffffff` or `#f6f3ec` |
| Mark and crane illustration | `#f2691e` | `#ffffff`, `#f6f3ec`, or `#33261d` |

### Brand separation

PH-Composer is independent of Phius and independent of PH-Tools. Do not introduce Phius teal or navy, and do not introduce PH-Tools teal, magenta, or the Outfit typeface.

## 3. Typography

- **Web, documentation, and tutorials**: **Figtree** (weight 700 for headlines and the `PH-Composer` wordmark; 400 and 500 for body copy) paired with **DM Mono** (weight 400 and 500 for product sub-labels, code, and metadata). Self-host font files on public web properties rather than loading them from third-party CDNs at runtime.
- **In-app SketchUp panels**: keep the operating system's native sans-serif font stack so the panel reads as part of SketchUp. Do not bundle Figtree into the SketchUp extension panel.

## 4. Name and trademark policy

PH-Composer source code in public repositories is licensed under `AGPL-3.0-or-later` (see each repository's `LICENSE` file for exact terms).

The **PH-Composer** name and the **Open Floorplan** mark are reserved for official PH-Composer releases:

- **Forks and modified distributions** must choose a distinct name and icon so users are not confused about what is an official release.
- **Third-party extensions, library providers, and exporters** may use accurate nominative phrasing such as `"for PH-Composer"` or `"compatible with PH-Composer"` to describe interoperability, without implying official endorsement.
- **Do not** alter the mark's proportions, outline or hatch the courtyard, or combine the mark with other logos.
