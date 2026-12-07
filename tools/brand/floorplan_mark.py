# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Draw the PH-Composer "Open Floorplan" mark as deterministic standalone SVG.

The mark is three architectural foreground forms (Espresso L-wall, Maple L-wall,
and a bright corner accent module) framing a white negative-space courtyard.

Usage:
    uv run tools/brand/floorplan_mark.py design-system/assets/svg
    uv run tools/brand/floorplan_mark.py design-system/assets/svg --product rhino=#23513a
    uv run tools/brand/floorplan_mark.py design-system/assets/svg --product-color #23513a --product-name rhino

Colours come from design-system/tokens.json (palette.py).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from palette import BLUE, ESPRESSO, GREEN, MAPLE, MONO_INK, ORANGE, WARM_WHITE

CURRENT = "currentColor"

VIEW_BOX = "0 0 64 64"

DEFAULT_PRODUCTS: dict[str, str] = {
    "sketchup": ORANGE,
    "revive": BLUE,
}

HEX_COLOUR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

WALL_A_PATH = (
    "M 10 12 A 2 2 0 0 1 12 10 H 18 A 2 2 0 0 1 20 12 V 44 H 34 "
    "A 2 2 0 0 1 36 46 V 52 A 2 2 0 0 1 34 54 H 12 A 2 2 0 0 1 10 52 Z"
)
WALL_B_PATH = (
    "M 26 10 H 52 A 2 2 0 0 1 54 12 V 32 A 2 2 0 0 1 52 34 H 46 "
    "A 2 2 0 0 1 44 32 V 20 H 26 A 2 2 0 0 1 24 18 V 12 A 2 2 0 0 1 26 10 Z"
)


def validate_hex(colour: str) -> str:
    """Validate and normalize a 6-digit hex colour string."""
    normalized = colour.strip().lower()
    if not HEX_COLOUR_RE.match(normalized):
        raise ValueError(f"Expected 6-digit hex colour (#rrggbb), got {colour!r}")
    return normalized


def validate_slug(name: str) -> str:
    """Validate a lowercase product slug for file naming."""
    slug = name.strip().lower()
    if not SLUG_RE.match(slug):
        raise ValueError(f"Expected lowercase product slug (a-z, 0-9, -), got {name!r}")
    return slug


def parse_product_spec(spec: str) -> tuple[str, str]:
    """Parse a `name=#rrggbb` product specification."""
    if "=" not in spec:
        raise argparse.ArgumentTypeError(f"Expected NAME=#RRGGBB, got {spec!r}")
    raw_name, raw_hex = spec.split("=", 1)
    try:
        return validate_slug(raw_name), validate_hex(raw_hex)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def floorplan_mark(
    accent: str = GREEN,
    espresso: str = ESPRESSO,
    maple: str = MAPLE,
) -> tuple[str, str]:
    """Return `(viewBox, svg_body)` for the Open Floorplan mark."""
    body = "\n".join(
        (
            f'<path d="{WALL_A_PATH}" fill="{espresso}"/>',
            f'<path d="{WALL_B_PATH}" fill="{maple}"/>',
            f'<rect x="42" y="40" width="12" height="14" rx="2.5" fill="{accent}"/>',
        )
    )
    return VIEW_BOX, body


def docs_mark(
    espresso: str = ESPRESSO,
    maple: str = MAPLE,
    heading: str = GREEN,
    line_ink: str = WARM_WHITE,
) -> tuple[str, str]:
    """Return `(viewBox, svg_body)` for the Open Floorplan docs variant."""
    body = "\n".join(
        (
            f'<path d="{WALL_A_PATH}" fill="{espresso}"/>',
            f'<path d="{WALL_B_PATH}" fill="{maple}"/>',
            f'<rect x="42" y="40" width="12" height="14" rx="2.5" fill="{espresso}"/>',
            f'<rect x="44.5" y="43" width="7" height="1.6" rx="0.8" fill="{heading}"/>',
            f'<rect x="44.5" y="46.2" width="7" height="1.5" rx="0.75" fill="{line_ink}"/>',
            f'<rect x="44.5" y="49.3" width="4.8" height="1.5" rx="0.75" fill="{line_ink}"/>',
        )
    )
    return VIEW_BOX, body


def design_mark(
    espresso: str = ESPRESSO,
    maple: str = MAPLE,
    green: str = GREEN,
    orange: str = ORANGE,
    blue: str = BLUE,
) -> tuple[str, str]:
    """Return `(viewBox, svg_body)` for the Open Floorplan design-system variant."""
    body = "\n".join(
        (
            f'<path d="{WALL_A_PATH}" fill="{espresso}"/>',
            f'<path d="{WALL_B_PATH}" fill="{maple}"/>',
            f'<rect x="42" y="40" width="5.2" height="6.2" rx="1.2" fill="{green}"/>',
            f'<rect x="48.8" y="40" width="5.2" height="6.2" rx="1.2" fill="{orange}"/>',
            f'<rect x="42" y="47.8" width="5.2" height="6.2" rx="1.2" fill="{blue}"/>',
            f'<rect x="48.8" y="47.8" width="5.2" height="6.2" rx="1.2" fill="{espresso}"/>',
        )
    )
    return VIEW_BOX, body


def format_svg(view_box: str, body: str, size: int | None = None) -> str:
    """Format one standalone SVG document."""
    dims = "" if size is None else f' width="{size}" height="{size}"'
    return f'<svg xmlns="http://www.w3.org/2000/svg"{dims} viewBox="{view_box}">\n{body}\n</svg>\n'


def write_svg(path: Path, view_box: str, body: str, size: int | None = None) -> None:
    """Write one standalone SVG file."""
    path.write_text(format_svg(view_box, body, size=size), encoding="utf-8")


def build_variants(products: dict[str, str]) -> dict[str, tuple[str, str]]:
    """Build all canonical Open Floorplan SVG variants plus product variants."""
    variants: dict[str, tuple[str, str]] = {
        "mark": floorplan_mark(accent=GREEN, espresso=ESPRESSO, maple=MAPLE),
        "mark-dark": floorplan_mark(accent=GREEN, espresso=WARM_WHITE, maple=MAPLE),
        "mark-mono": floorplan_mark(accent=MONO_INK, espresso=MONO_INK, maple=MONO_INK),
        "mark-mono-dark": floorplan_mark(
            accent=WARM_WHITE, espresso=WARM_WHITE, maple=WARM_WHITE
        ),
        "mark-product": floorplan_mark(accent=CURRENT, espresso=ESPRESSO, maple=MAPLE),
        "mark-docs": docs_mark(
            espresso=ESPRESSO, maple=MAPLE, heading=GREEN, line_ink=WARM_WHITE
        ),
        "mark-docs-dark": docs_mark(
            espresso=WARM_WHITE, maple=MAPLE, heading=GREEN, line_ink=ESPRESSO
        ),
        "mark-design": design_mark(
            espresso=ESPRESSO, maple=MAPLE, green=GREEN, orange=ORANGE, blue=BLUE
        ),
        "mark-design-dark": design_mark(
            espresso=WARM_WHITE, maple=MAPLE, green=GREEN, orange=ORANGE, blue=BLUE
        ),
    }
    for name, colour in products.items():
        variants[f"mark-{name}"] = floorplan_mark(
            accent=colour, espresso=ESPRESSO, maple=MAPLE
        )
        variants[f"mark-{name}-dark"] = floorplan_mark(
            accent=colour, espresso=WARM_WHITE, maple=MAPLE
        )
    return variants


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Generate PH-Composer Open Floorplan mark SVG assets."
    )
    parser.add_argument("out_dir", type=Path, help="Output directory for SVG files.")
    parser.add_argument(
        "--product",
        action="append",
        type=parse_product_spec,
        default=[],
        metavar="NAME=#RRGGBB",
        help="Additional product variant to emit (repeatable, e.g. --product rhino=#23513a).",
    )
    parser.add_argument(
        "--product-color",
        dest="product_color",
        help="Single extra product hex colour (#rrggbb), paired with --product-name.",
    )
    parser.add_argument(
        "--product-name",
        dest="product_name",
        default="custom",
        help="Product slug for --product-color (default: custom).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """Write every variant of the mark into `out_dir`."""
    args = parse_args(argv)
    products = dict(DEFAULT_PRODUCTS)
    for name, colour in args.product:
        products[name] = colour
    if args.product_color is not None:
        products[validate_slug(args.product_name)] = validate_hex(args.product_color)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, (view_box, body) in build_variants(products).items():
        write_svg(args.out_dir / f"{name}.svg", view_box, body)


if __name__ == "__main__":
    main()
