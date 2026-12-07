# Brand kit generator

Writes every file under [`design-system/assets/`](../../design-system/assets/). The usage rules and the asset inventory are in [design-system/brand.md](../../design-system/brand.md).

- `floorplan_mark.py`: zero-dependency, deterministic SVG generator for the Open Floorplan mark (`mark`, `mark-dark`, `mark-mono`, `mark-mono-dark`, `mark-product`, `mark-sketchup`, `mark-sketchup-dark`, `mark-revive`, `mark-revive-dark`, `mark-docs`, `mark-docs-dark`, `mark-design`, `mark-design-dark`).
- `lift_mark.py`: kept for the alpha `crane` illustration.
- `export_kit.py`: exports the SVGs, PNGs (16 to 1024 px), 128 pt vector PDFs, SketchUp toolbar icons, light and dark lockups (SVG and 1x/2x/4x PNG), web favicons, the 1200×630 social preview and the branded QR codes.
- `palette.py`: reads the brand colours from [design-system/tokens.json](../../design-system/tokens.json). No colour is defined in the generator itself; change a brand colour in tokens.json, then re-export. Only the crane's illustration shades (`SHADE`, `GLASS` in `lift_mark.py`) are local.

Run from the repository root:

```bash
# SVGs only, no dependencies
uv run tools/brand/floorplan_mark.py design-system/assets/svg

# A custom product colour variant
uv run tools/brand/floorplan_mark.py /tmp/out --product-color '#23513a' --product-name custom

# The full kit (needs libcairo; on macOS via Homebrew)
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run tools/brand/export_kit.py

# Lint
ruff check tools/brand/ && ruff format --check tools/brand/
```

After re-exporting, update the vendored copies listed in [brand.md](../../design-system/brand.md#vendored-copies), and run `python3 tools/build_tokens.py` and `python3 tools/build_gallery.py` if tokens changed.

PNG and PDF bytes depend on the local cairo and Pillow versions, so a re-export can change their bytes without changing the picture; commit binary exports only when a mark or colour changed.
