# PH-Composer Brand Assets

Source of record for the PH-Composer Open Floorplan mark, alpha crane illustration, wordmark lockups, SketchUp icon exports, web favicons, CSS brand tokens, and usage guidelines.

See [BRAND_USAGE.md](BRAND_USAGE.md) for clear space, minimum sizes, palette contrast rules, typography, and the trademark policy. Open [index.html](index.html) in a browser to inspect the static proof sheet at actual pixel sizes across `#ffffff`, `#f6f3ec`, `#f3f3f7`, and `#33261d` grounds.

## Layout

- `generator/floorplan_mark.py`: zero-dependency deterministic SVG generator for the Open Floorplan mark (`mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`).
- `generator/lift_mark.py`: retained for the alpha `crane` illustration (`crane.svg` / `crane-*.png`).
- `generator/export_kit.py`: exports SVGs, PNGs (`16` to `512` px), SketchUp vector icons (`SVG` + `PDF`), lockups, web favicons, `1200x630` social preview card, and branded QR codes.
- `tokens/brand.css`: shared web CSS custom properties.
- `assets/svg/`: canonical standalone SVGs (`mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`, `crane`).
- `assets/png/`: raster PNGs at `16`, `24`, `32`, `64`, `128`, `256`, and `512` px for `mark`, `mark-sketchup`, and `mark-mono` (plus `crane` at `64`–`512` px).
- `assets/sketchup/`: compiled toolbar vector icons (`mark.svg`, `mark.pdf`, `mark-sketchup.svg`, `mark-sketchup.pdf`) and extension icon (`extension-icon-256.png`).
- `assets/lockups/`: horizontal and stacked wordmark lockups for the suite and PH-Composer for SketchUp.
- `assets/web/`: `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, and `social-preview.png`.
- `assets/qr/`: static QR codes for `https://ph-composer.com` (plain and branded with Open Floorplan).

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
