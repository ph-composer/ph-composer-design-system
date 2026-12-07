# Brand

How to use the PH-Composer name, the Open Floorplan mark, the brand palette and the web typefaces. The colours named here are tokens in [tokens.json](tokens.json), the one place each is defined; [tokens.css](tokens.css) carries them as CSS variables, and the mark generator in [`tools/brand/`](../tools/brand/) reads them from the same file. Open [brand-proof.html](brand-proof.html) to see every mark and lockup at actual pixel sizes on each ground.

## 1. The Open Floorplan mark

The PH-Composer mark is an open architectural floorplan formed by three foreground shapes (a `phc-espresso` wall, a `phc-maple` wall and an accent module) framing white negative space:

- **Suite and default SketchUp mark (`mark.svg`)**: `phc-green` corner module. Use for the PH-Composer suite, PH-Composer for SketchUp (the flagship product), web pages, favicons and shared documentation.
- **Dark-ground variant (`mark-dark.svg`)**: the espresso wall turns `phc-white` for `phc-espresso` footers, hero sections and dark tabs, keeping `phc-maple` and `phc-green`.
- **One-colour solid (`mark-mono.svg`, `mark-mono-dark.svg`)**: a single flat ink (`phc-mono` on light grounds, `phc-white` on dark grounds) with crisp doorway thresholds, so the mark reads cleanly at 16 to 24 px and in single-ink print.
- **Alternate orange product variant (`mark-sketchup.svg`)**: `phc-orange` corner module, kept for SketchUp product lockups (`for SketchUp`).
- **REVIVE product variant (`mark-revive.svg`, `mark-revive-dark.svg`)**: `phc-blue` corner module for PH-Composer REVIVE (`REVIVE`).
- **Documentation variant (`mark-docs.svg`, `mark-docs-dark.svg`)**: minimal document sheet inside the corner module for documentation and website properties (`Docs`).
- **Design System variant (`mark-design.svg`, `mark-design-dark.svg`)**: 2x2 brand-palette swatch grid inside the corner module for design-system properties (`Design System`).
- **Alpha splash illustration (`crane.svg`)**: a tower crane holding the lifted block, for alpha empty states and hero artwork while PH-Composer is in alpha.

### Clear space and minimum sizes

- **Clear space**: keep a margin of at least 25% of the mark's width on all four sides, free of text, borders and other graphics.
- **Minimum sizes**: the mark (`mark.svg`, `mark-mono.svg`) 16 px digital (24 px is the standard SketchUp toolbar size); the horizontal lockup 160 px wide; the stacked lockup 120 px wide.

### Negative-space ground rule

The mark uses only three foreground inks (espresso, maple, and green or orange). White lives strictly as negative space inside the courtyard and doorway thresholds, so the mark stays legible directly on `paper` (#ffffff), `phc-white`, the panel's `surface-alt` and `phc-espresso` (using `mark-dark.svg`) without outlines or a tinted frame.

## 2. Colour

One palette serves both surfaces. The brand palette (`phc-*`) is what the marks and web pages use, under those exact CSS variable names. The SketchUp panel takes its own token names (see the [guidelines](README.md#colour)): where a panel colour is a brand colour it is an alias of it, so `interaction-highlight` is `phc-espresso` and `interaction-highlight-hover` is `phc-mono`. Its neutrals are SketchUp greys, not the warm web neutrals, so the panel reads as part of SketchUp.

### Brand palette

| Token | Hex | Role |
| --- | --- | --- |
| `phc-white` | `#f6f3ec` | Warm page tint (`phc-surface-tinted`), dark-ground ink (`mark-dark`), negative space |
| `phc-maple` | `#d9a66b` | Floorplan wall, warm accents |
| `phc-maple-deep` | `#c68a4e` | Rules and dividers |
| `phc-green` | `#b8d430` | Suite corner module and product colour (`phc-product-suite`), bright accent |
| `phc-orange` | `#f2691e` | Crane illustration, SketchUp product module (`phc-product-sketchup`) |
| `phc-blue` | `#2d7dd2` | REVIVE product module (`phc-product-revive`) |
| `phc-blue-text` | `#1f5fa3` | REVIVE lockup subtitle and blue text on light grounds |
| `phc-espresso` | `#33261d` | Floorplan wall, web text (`phc-ink`), dark grounds, the panel's interaction colour |
| `phc-mono` | `#241a13` | Single-ink print and monochrome marks |

Web pages also use `phc-surface` (#ffffff) for cards, `phc-border` (#d8d2c6) for rules and `phc-ink-muted` (#5b5148) for secondary text.

### Accessible orange for text and buttons

Never put dark text on orange, or white text on `phc-orange` at button size.

| Role | Foreground | Background |
| --- | --- | --- |
| Primary web button | `#ffffff` | `phc-orange-button` (hover `phc-orange-button-hover`) |
| Orange text or product label on a light ground | `phc-orange-text` | `#ffffff` or `phc-white` |
| Mark and crane illustration | `phc-orange` | `#ffffff`, `phc-white` or `phc-espresso` |

`phc-green` is never a text colour. In the panel, a checked checkbox uses `chosen-accent` (#7d9415), the brand green darkened until its border and white tick read on white.

### Brand separation

PH-Composer is independent of Phius and of PH-Tools. Do not introduce Phius teal or navy, or PH-Tools teal, magenta or the Outfit typeface.

## 3. Typography

- **Web, documentation and tutorials**: **Figtree** (`--font-web`; 700 for headlines and the `PH-Composer` wordmark, 400 and 500 for body copy) with **DM Mono** (`--font-web-mono`; 400 and 500 for product sub-labels, code and metadata). The `web-headline`, `web-body` and `web-label` styles in tokens.json give the sizes. Self-host the font files on public web properties instead of loading them from a third-party CDN at runtime.
- **In-app SketchUp panels**: the operating system's sans-serif stack (`--font-sans`) so the panel reads as part of SketchUp. Do not bundle Figtree into the extension.

## 4. Name and trademark policy

PH-Composer source code in public repositories is licensed under `AGPL-3.0-or-later` (see each repository's `LICENSE` file for exact terms).

The **PH-Composer** name and the **Open Floorplan** mark are reserved for official PH-Composer releases:

- **Forks and modified distributions** must choose a distinct name and icon so users are not confused about what is an official release.
- **Third-party extensions, library providers and exporters** may use accurate nominative phrasing such as "for PH-Composer" or "compatible with PH-Composer" to describe interoperability, without implying official endorsement.
- **Do not** alter the mark's proportions, outline or hatch the courtyard, or combine the mark with other logos.

## 5. The asset kit

Everything under [`assets/`](assets/) is generated by [`tools/brand/`](../tools/brand/README.md); change the generator, not the files.

| Folder | Contents |
| --- | --- |
| `assets/svg/` | Canonical standalone SVGs: `mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`, `mark-sketchup-dark`, `mark-revive`, `mark-revive-dark`, `mark-docs`, `mark-docs-dark`, `mark-design`, `mark-design-dark`, `crane` |
| `assets/png/` | PNGs at 16, 24, 32, 48, 64, 128, 256, 512 and 1024 px for each mark variant, and `crane` at 64 to 1024 px |
| `assets/pdf/` | 128 pt vector PDFs of the mark variants and `crane` |
| `assets/sketchup/` | SketchUp toolbar icons (`mark.svg`/`.pdf`, `mark-sketchup.svg`/`.pdf`), 24 and 48 px toolbar PNGs, `extension-icon-256.png` |
| `assets/lockups/` | Light and dark horizontal (320×80) and stacked (240×176 suite, 240×196 subtitled) wordmark lockups (`suite`, `sketchup`, `revive`, `docs`, `design`), SVG and PNG at 1x, 2x and 4x |
| `assets/web/` | `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `social-preview.svg` and `.png` (1200×630) |
| `assets/qr/` | QR codes for `https://ph-composer.com`, plain and branded, SVG and 1200×1200 PNG |

### Vendored copies

Product repositories vendor exact copies of the files they ship. After re-exporting, update them:

| Source in this repository | Copy |
| --- | --- |
| `design-system/assets/svg/mark.svg` | `ph-composer-skp/src/ph_composer/html/brand/mark.svg` |
| `design-system/assets/svg/crane.svg` | `ph-composer-skp/src/ph_composer/html/brand/crane.svg` |
| `design-system/assets/sketchup/mark.svg` | `ph-composer-skp/src/ph_composer/icons/mark.svg` |
| `design-system/assets/sketchup/mark.pdf` | `ph-composer-skp/src/ph_composer/icons/mark.pdf` |
| `design-system/assets/sketchup/extension-icon-256.png` | `ph-composer-skp/assets/extension-icon-256.png` |
| `design-system/tokens.css` | `ph-composer.github.io/src/styles/tokens.css` |
| `design-system/assets/svg/mark.svg` | `ph-composer.github.io/public/img/mark.svg` |
| `design-system/assets/svg/crane.svg` | `ph-composer.github.io/public/img/crane.svg` |
| `design-system/assets/web/favicon.svg` | `ph-composer.github.io/public/favicon.svg` |
| `design-system/assets/web/favicon.ico` | `ph-composer.github.io/public/favicon.ico` |
| `design-system/assets/web/apple-touch-icon.png` | `ph-composer.github.io/public/apple-touch-icon.png` |
| `design-system/assets/web/social-preview.png` | `ph-composer.github.io/public/social-preview.png` |
