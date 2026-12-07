# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "cairosvg>=2.7.1",
#   "pillow>=10.4.0",
# ]
# ///
"""Export the complete PH-Composer brand asset kit from `floorplan_mark.py` (and alpha `crane` from `lift_mark.py`).

Run from the repository root:
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run tools/brand/export_kit.py

Writes design-system/assets/. Colours come from design-system/tokens.json (palette.py).
"""

from __future__ import annotations

import io
import re
import sys
from pathlib import Path

import cairosvg
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import floorplan_mark
import lift_mark
from palette import (
    BLUE_TEXT,
    ESPRESSO,
    INK_MUTED,
    MAPLE,
    MAPLE_DEEP,
    ORANGE_TEXT,
    WARM_WHITE,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "design-system" / "assets"
SVG_DIR = ASSETS_DIR / "svg"
PNG_DIR = ASSETS_DIR / "png"
PDF_DIR = ASSETS_DIR / "pdf"
SKETCHUP_DIR = ASSETS_DIR / "sketchup"
LOCKUPS_DIR = ASSETS_DIR / "lockups"
WEB_DIR = ASSETS_DIR / "web"
QR_DIR = ASSETS_DIR / "qr"

PNG_SIZES = (16, 24, 32, 48, 64, 128, 256, 512, 1024)
CRANE_PNG_SIZES = (64, 128, 256, 512, 1024)
LOCKUP_SCALES = (1, 2, 4)


def render_png_bytes(svg_text: str, width: int, height: int | None = None) -> bytes:
    """Rasterize SVG text to PNG bytes at exact pixel dimensions."""
    return cairosvg.svg2png(
        bytestring=svg_text.encode("utf-8"),
        output_width=width,
        output_height=height or width,
    )


def render_pdf_bytes(svg_text: str, width_pt: int = 24, height_pt: int = 24) -> bytes:
    """Convert SVG text to a vector PDF sized in points."""
    return cairosvg.svg2pdf(
        bytestring=svg_text.encode("utf-8"),
        output_width=width_pt,
        output_height=height_pt,
    )


def remove_legacy_lift_files() -> None:
    """Remove superseded Lift mark exports while keeping crane assets."""
    for folder in (SVG_DIR, PNG_DIR, SKETCHUP_DIR):
        if folder.exists():
            for path in folder.glob("lift*"):
                path.unlink()


def export_svgs() -> dict[str, tuple[str, str]]:
    """Generate and write all canonical Open Floorplan SVGs plus the alpha crane SVG."""
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    variants = floorplan_mark.build_variants(floorplan_mark.DEFAULT_PRODUCTS)
    variants["crane"] = lift_mark.crane_mark()
    for name, (view_box, body) in variants.items():
        floorplan_mark.write_svg(SVG_DIR / f"{name}.svg", view_box, body)
    return variants


def export_pngs(variants: dict[str, tuple[str, str]]) -> None:
    """Export PNGs at every required size for all light/dark mark variants and alpha crane."""
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    for base in (
        "mark",
        "mark-dark",
        "mark-mono",
        "mark-mono-dark",
        "mark-sketchup",
        "mark-sketchup-dark",
        "mark-revive",
        "mark-revive-dark",
        "mark-docs",
        "mark-docs-dark",
        "mark-design",
        "mark-design-dark",
    ):
        view_box, body = variants[base]
        for size in PNG_SIZES:
            svg_text = floorplan_mark.format_svg(view_box, body, size=size)
            (PNG_DIR / f"{base}-{size}.png").write_bytes(
                render_png_bytes(svg_text, size)
            )

    crane_vb, crane_body = variants["crane"]
    for size in CRANE_PNG_SIZES:
        svg_text = floorplan_mark.format_svg(crane_vb, crane_body, size=size)
        (PNG_DIR / f"crane-{size}.png").write_bytes(render_png_bytes(svg_text, size))


def export_pdfs(variants: dict[str, tuple[str, str]]) -> None:
    """Export scalable 128pt vector PDFs for all mark variants and alpha crane."""
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for base in (
        "mark",
        "mark-dark",
        "mark-mono",
        "mark-mono-dark",
        "mark-sketchup",
        "mark-sketchup-dark",
        "mark-revive",
        "mark-revive-dark",
        "mark-docs",
        "mark-docs-dark",
        "mark-design",
        "mark-design-dark",
        "crane",
    ):
        view_box, body = variants[base]
        svg_text = floorplan_mark.format_svg(view_box, body, size=128)
        (PDF_DIR / f"{base}.pdf").write_bytes(render_pdf_bytes(svg_text, 128, 128))


def export_sketchup_icons(variants: dict[str, tuple[str, str]]) -> None:
    """Export SketchUp toolbar vector icons (SVG for Windows, PDF for macOS) and PNGs."""
    SKETCHUP_DIR.mkdir(parents=True, exist_ok=True)

    for variant_key, prefix in (("mark", "mark"), ("mark-sketchup", "mark-sketchup")):
        vb, body = variants[variant_key]
        toolbar_svg = floorplan_mark.format_svg(vb, body, size=24)
        (SKETCHUP_DIR / f"{prefix}.svg").write_text(toolbar_svg, encoding="utf-8")
        (SKETCHUP_DIR / f"{prefix}.pdf").write_bytes(
            render_pdf_bytes(toolbar_svg, 24, 24)
        )
        (SKETCHUP_DIR / f"{prefix}-24.png").write_bytes(
            render_png_bytes(toolbar_svg, 24)
        )
        (SKETCHUP_DIR / f"{prefix}-48.png").write_bytes(
            render_png_bytes(toolbar_svg, 48)
        )

    vb_full, body_full = variants["mark"]
    ext_svg = floorplan_mark.format_svg(vb_full, body_full, size=256)
    (SKETCHUP_DIR / "extension-icon-256.png").write_bytes(
        render_png_bytes(ext_svg, 256)
    )


def lockup_horizontal_svg(
    mark_vb: str,
    mark_body: str,
    subtitle: str | None = None,
    subtitle_colour: str = ORANGE_TEXT,
    wordmark_colour: str = ESPRESSO,
) -> str:
    """Horizontal lockup: Open Floorplan mark beside Figtree 700 wordmark."""
    if subtitle is None:
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="80" viewBox="0 0 320 80">\n'
            f'  <svg x="4" y="4" width="72" height="72" viewBox="{mark_vb}">\n'
            f"{mark_body}\n"
            "  </svg>\n"
            f'  <text x="88" y="51" fill="{wordmark_colour}" font-family="Figtree, system-ui, -apple-system, sans-serif" '
            'font-size="32" font-weight="700" letter-spacing="-0.64">PH-Composer</text>\n'
            "</svg>\n"
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="80" viewBox="0 0 320 80">\n'
        f'  <svg x="4" y="4" width="72" height="72" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        f'  <text x="88" y="42" fill="{wordmark_colour}" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="28" font-weight="700" letter-spacing="-0.56">PH-Composer</text>\n'
        f'  <text x="89" y="62" fill="{subtitle_colour}" font-family="DM Mono, ui-monospace, monospace" '
        f'font-size="14" font-weight="500">{subtitle}</text>\n'
        "</svg>\n"
    )


def lockup_stacked_svg(
    mark_vb: str,
    mark_body: str,
    subtitle: str | None = None,
    subtitle_colour: str = ORANGE_TEXT,
    wordmark_colour: str = ESPRESSO,
) -> str:
    """Stacked lockup: centred Open Floorplan mark above Figtree 700 wordmark."""
    height = 176 if subtitle is None else 196
    sub_el = (
        ""
        if subtitle is None
        else (
            f'  <text x="120" y="176" text-anchor="middle" fill="{subtitle_colour}" '
            'font-family="DM Mono, ui-monospace, monospace" font-size="14" font-weight="500">'
            f"{subtitle}</text>\n"
        )
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="{height}" viewBox="0 0 240 {height}">\n'
        f'  <svg x="64" y="8" width="112" height="112" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        f'  <text x="120" y="152" text-anchor="middle" fill="{wordmark_colour}" '
        'font-family="Figtree, system-ui, -apple-system, sans-serif" font-size="28" font-weight="700" '
        'letter-spacing="-0.56">PH-Composer</text>\n'
        f"{sub_el}"
        "</svg>\n"
    )


def export_lockups(variants: dict[str, tuple[str, str]]) -> None:
    """Export light and dark horizontal/stacked wordmark lockups as SVGs and @1x/@2x/@4x PNGs."""
    LOCKUPS_DIR.mkdir(parents=True, exist_ok=True)
    suite_vb, suite_body = variants["mark"]
    suite_dark_vb, suite_dark_body = variants["mark-dark"]
    skp_vb, skp_body = variants["mark-sketchup"]
    skp_dark_vb, skp_dark_body = variants["mark-sketchup-dark"]
    revive_vb, revive_body = variants["mark-revive"]
    revive_dark_vb, revive_dark_body = variants["mark-revive-dark"]
    docs_vb, docs_body = variants["mark-docs"]
    docs_dark_vb, docs_dark_body = variants["mark-docs-dark"]
    design_vb, design_body = variants["mark-design"]
    design_dark_vb, design_dark_body = variants["mark-design-dark"]

    lockups = (
        (
            "lockup-suite-horizontal",
            lockup_horizontal_svg(suite_vb, suite_body),
            320,
            80,
        ),
        (
            "lockup-suite-stacked",
            lockup_stacked_svg(suite_vb, suite_body),
            240,
            176,
        ),
        (
            "lockup-sketchup-horizontal",
            lockup_horizontal_svg(skp_vb, skp_body, subtitle="for SketchUp"),
            320,
            80,
        ),
        (
            "lockup-sketchup-stacked",
            lockup_stacked_svg(skp_vb, skp_body, subtitle="for SketchUp"),
            240,
            196,
        ),
        (
            "lockup-revive-horizontal",
            lockup_horizontal_svg(
                revive_vb, revive_body, subtitle="REVIVE", subtitle_colour=BLUE_TEXT
            ),
            320,
            80,
        ),
        (
            "lockup-revive-stacked",
            lockup_stacked_svg(
                revive_vb, revive_body, subtitle="REVIVE", subtitle_colour=BLUE_TEXT
            ),
            240,
            196,
        ),
        (
            "lockup-docs-horizontal",
            lockup_horizontal_svg(
                docs_vb, docs_body, subtitle="Docs", subtitle_colour=INK_MUTED
            ),
            320,
            80,
        ),
        (
            "lockup-docs-stacked",
            lockup_stacked_svg(
                docs_vb, docs_body, subtitle="Docs", subtitle_colour=INK_MUTED
            ),
            240,
            196,
        ),
        (
            "lockup-design-horizontal",
            lockup_horizontal_svg(
                design_vb,
                design_body,
                subtitle="Design System",
                subtitle_colour=INK_MUTED,
            ),
            320,
            80,
        ),
        (
            "lockup-design-stacked",
            lockup_stacked_svg(
                design_vb,
                design_body,
                subtitle="Design System",
                subtitle_colour=INK_MUTED,
            ),
            240,
            196,
        ),
        (
            "lockup-suite-horizontal-dark",
            lockup_horizontal_svg(
                suite_dark_vb, suite_dark_body, wordmark_colour=WARM_WHITE
            ),
            320,
            80,
        ),
        (
            "lockup-suite-stacked-dark",
            lockup_stacked_svg(
                suite_dark_vb, suite_dark_body, wordmark_colour=WARM_WHITE
            ),
            240,
            176,
        ),
        (
            "lockup-sketchup-horizontal-dark",
            lockup_horizontal_svg(
                skp_dark_vb,
                skp_dark_body,
                subtitle="for SketchUp",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            320,
            80,
        ),
        (
            "lockup-sketchup-stacked-dark",
            lockup_stacked_svg(
                skp_dark_vb,
                skp_dark_body,
                subtitle="for SketchUp",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            240,
            196,
        ),
        (
            "lockup-revive-horizontal-dark",
            lockup_horizontal_svg(
                revive_dark_vb,
                revive_dark_body,
                subtitle="REVIVE",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            320,
            80,
        ),
        (
            "lockup-revive-stacked-dark",
            lockup_stacked_svg(
                revive_dark_vb,
                revive_dark_body,
                subtitle="REVIVE",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            240,
            196,
        ),
        (
            "lockup-docs-horizontal-dark",
            lockup_horizontal_svg(
                docs_dark_vb,
                docs_dark_body,
                subtitle="Docs",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            320,
            80,
        ),
        (
            "lockup-docs-stacked-dark",
            lockup_stacked_svg(
                docs_dark_vb,
                docs_dark_body,
                subtitle="Docs",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            240,
            196,
        ),
        (
            "lockup-design-horizontal-dark",
            lockup_horizontal_svg(
                design_dark_vb,
                design_dark_body,
                subtitle="Design System",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            320,
            80,
        ),
        (
            "lockup-design-stacked-dark",
            lockup_stacked_svg(
                design_dark_vb,
                design_dark_body,
                subtitle="Design System",
                subtitle_colour=MAPLE,
                wordmark_colour=WARM_WHITE,
            ),
            240,
            196,
        ),
    )

    for stem, svg_text, base_w, base_h in lockups:
        (LOCKUPS_DIR / f"{stem}.svg").write_text(svg_text, encoding="utf-8")
        for scale in LOCKUP_SCALES:
            suffix = "" if scale == 1 else f"@{scale}x"
            (LOCKUPS_DIR / f"{stem}{suffix}.png").write_bytes(
                render_png_bytes(svg_text, base_w * scale, base_h * scale)
            )


def export_web_assets(variants: dict[str, tuple[str, str]]) -> None:
    """Export favicons, apple-touch-icon, and 1200x630 social-preview card."""
    WEB_DIR.mkdir(parents=True, exist_ok=True)

    mark_vb, mark_body = variants["mark"]
    (WEB_DIR / "favicon.svg").write_text(
        floorplan_mark.format_svg(mark_vb, mark_body, size=32), encoding="utf-8"
    )

    ico_frames: list[Image.Image] = []
    for size in (16, 24, 32, 48):
        png_bytes = render_png_bytes(
            floorplan_mark.format_svg(mark_vb, mark_body, size=size), size
        )
        ico_frames.append(Image.open(io.BytesIO(png_bytes)).convert("RGBA"))
    ico_frames[0].save(
        WEB_DIR / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48)],
        append_images=ico_frames[1:],
    )

    # apple-touch-icon.png: 180x180 on the phc-white tinted ground
    touch_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="180" height="180" viewBox="0 0 180 180">\n'
        f'  <rect width="180" height="180" fill="{WARM_WHITE}"/>\n'
        f'  <svg x="22" y="22" width="136" height="136" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        "</svg>\n"
    )
    (WEB_DIR / "apple-touch-icon.png").write_bytes(
        render_png_bytes(touch_svg, 180, 180)
    )

    # social-preview.png: 1200x630 Open Floorplan mark + Figtree wordmark on the phc-white ground
    social_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">\n'
        f'  <rect width="1200" height="630" fill="{WARM_WHITE}"/>\n'
        f'  <rect x="0" y="618" width="1200" height="12" fill="{MAPLE_DEEP}"/>\n'
        f'  <svg x="730" y="105" width="400" height="400" viewBox="{mark_vb}">\n'
        f"{mark_body}\n"
        "  </svg>\n"
        f'  <text x="84" y="250" fill="{ESPRESSO}" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="76" font-weight="700" letter-spacing="-1.5">PH-Composer</text>\n'
        f'  <text x="86" y="318" fill="{ESPRESSO}" font-family="Figtree, system-ui, -apple-system, sans-serif" '
        'font-size="34" font-weight="500">Model passive buildings in SketchUp.</text>\n'
        f'  <text x="86" y="388" fill="{INK_MUTED}" font-family="DM Mono, ui-monospace, monospace" '
        'font-size="20" font-weight="400">Open-source Phius modeling · SKP to HBJSON</text>\n'
        "</svg>\n"
    )
    (WEB_DIR / "social-preview.svg").write_text(social_svg, encoding="utf-8")
    (WEB_DIR / "social-preview.png").write_bytes(
        render_png_bytes(social_svg, 1200, 630)
    )


def update_branded_qr_codes(variants: dict[str, tuple[str, str]]) -> None:
    """Replace the center emblem in branded QR SVGs and re-rasterize their PNGs."""
    brand_vb, brand_body = variants["mark"]
    _, bw_body = floorplan_mark.floorplan_mark(
        accent="#000000", espresso="#000000", maple="#000000"
    )

    embed_re = re.compile(
        r'<svg x="160\.0" y="160\.0".*?</svg>\s*(?=</svg>)', re.DOTALL
    )
    for stem, body in (
        ("qr-ph-composer-brand", brand_body),
        ("qr-ph-composer-bw", bw_body),
    ):
        svg_path = QR_DIR / f"{stem}.svg"
        if not svg_path.exists():
            continue
        original = svg_path.read_text(encoding="utf-8")
        replacement = (
            f'<svg x="160.0" y="160.0" width="50" height="50" viewBox="{brand_vb}" '
            'shape-rendering="geometricPrecision">\n'
            f"{body}\n"
            "</svg>\n"
        )
        updated, count = embed_re.subn(replacement, original, count=1)
        if count != 1:
            raise RuntimeError(
                f"Expected 1 center <svg> embed in {svg_path}, found {count}"
            )
        svg_path.write_text(updated, encoding="utf-8")
        (QR_DIR / f"{stem}.png").write_bytes(render_png_bytes(updated, 1200, 1200))


def main() -> None:
    """Run the full brand asset export."""
    remove_legacy_lift_files()
    variants = export_svgs()
    export_pngs(variants)
    export_pdfs(variants)
    export_sketchup_icons(variants)
    export_lockups(variants)
    export_web_assets(variants)
    update_branded_qr_codes(variants)


if __name__ == "__main__":
    main()
