# PH-Composer Brand Assets

This folder was `ph-composer/brand`; it moved into the [PH-Composer Design System](../README.md) on 2026-12-07 with its history. Run the commands below from this `brand/` folder. Paths in this file are relative to it.

Source of record for the PH-Composer Open Floorplan mark, alpha crane illustration, wordmark lockups, SketchUp icon exports, web favicons, CSS brand tokens, and usage guidelines.

See [BRAND_USAGE.md](BRAND_USAGE.md) for clear space, minimum sizes, palette contrast rules, typography, and the trademark policy. Open [index.html](index.html) in a browser to inspect the static proof sheet at actual pixel sizes across `#ffffff`, `#f6f3ec`, `#f3f3f7`, and `#33261d` grounds.

## Layout

- `generator/floorplan_mark.py`: zero-dependency deterministic SVG generator for the Open Floorplan mark (`mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`, `mark-sketchup-dark`).
- `generator/lift_mark.py`: retained for the alpha `crane` illustration (`crane.svg` / `crane-*.png`).
- `generator/export_kit.py`: exports SVGs, PNGs (`16` to `1024` px), standalone vector PDFs (`128pt`), SketchUp vector icons (`SVG` + `PDF`), light and dark lockups (SVG + `@1x`/`@2x`/`@4x` PNGs), web favicons, `1200x630` social preview card, and branded QR codes.
- `tokens/brand.css`: shared web CSS custom properties.
- `assets/svg/`: canonical standalone SVGs (`mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`, `mark-sketchup-dark`, `crane`).
- `assets/png/`: raster PNGs at `16`, `24`, `32`, `48`, `64`, `128`, `256`, `512`, and `1024` px for `mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-sketchup`, and `mark-sketchup-dark` (plus `crane` at `64`–`1024` px).
- `assets/pdf/`: scalable `128pt × 128pt` vector PDFs for all 6 Open Floorplan mark variants and the alpha `crane`.
- `assets/sketchup/`: compiled toolbar vector icons (`mark.svg`, `mark.pdf`, `mark-sketchup.svg`, `mark-sketchup.pdf`), `24`/`48` px toolbar PNGs, and extension icon (`extension-icon-256.png`).
- `assets/lockups/`: light and dark horizontal (`320×80`) and stacked (`240×176` suite, `240×196` SketchUp) wordmark lockups as SVG and PNG (`@1x`, `@2x`, `@4x`).
- `assets/web/`: `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `social-preview.svg`, and `social-preview.png`.
- `assets/qr/`: static QR codes for `https://ph-composer.com` (plain and branded with Open Floorplan, SVG + `1200×1200` PNG).

## Synced runtime copies

Downstream repositories vendor exact runtime copies from `assets/` above:

| Canonical asset | Synced copy |
| --- | --- |
| `assets/svg/mark.svg` | `ph-composer-skp/src/ph_composer/html/brand/mark.svg` |
| `assets/svg/crane.svg` | `ph-composer-skp/src/ph_composer/html/brand/crane.svg` |
| `assets/sketchup/mark.svg` | `ph-composer-skp/src/ph_composer/icons/mark.svg` |
| `assets/sketchup/mark.pdf` | `ph-composer-skp/src/ph_composer/icons/mark.pdf` |
| `assets/sketchup/extension-icon-256.png` | `ph-composer-skp/assets/extension-icon-256.png` |
| `assets/svg/mark.svg` | `ph-composer.github.io/public/img/mark.svg` |
| `assets/svg/crane.svg` | `ph-composer.github.io/public/img/crane.svg` |
| `assets/web/favicon.svg` | `ph-composer.github.io/public/favicon.svg` |
| `assets/web/favicon.ico` | `ph-composer.github.io/public/favicon.ico` |
| `assets/web/apple-touch-icon.png` | `ph-composer.github.io/public/apple-touch-icon.png` |
| `assets/web/social-preview.png` | `ph-composer.github.io/public/social-preview.png` |

## Regenerating assets

Generate SVGs only (no external dependencies):

```bash
uv run generator/floorplan_mark.py assets/svg
```

Generate a custom product colour variant:

```bash
uv run generator/floorplan_mark.py /tmp/out --product-color '#23513a' --product-name custom
```

Export the full kit (requires `libcairo` on macOS via Homebrew):

```bash
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run generator/export_kit.py
```

Lint and format-check the generator:

```bash
ruff check generator/
ruff format --check generator/
```
