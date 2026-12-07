#!/usr/bin/env python3
"""Compare design-system/components/bundle.css with a ph-composer-skp checkout.

    python3 tools/check_bundle.py ../ph-composer-skp

bundle.css is a verbatim copy of the panel's shared stylesheets, one section per file,
each opened by a line of the form `/* ===== src/ph_composer/html/<file>.css ===== */`.
This prints, for each section, whether it matches the checkout's file byte for byte,
then lists stylesheets that the checkout's index.html links but the bundle leaves out
(feature and drawing styles are left out on purpose). Exit status 1 when a bundled
section differs or its source is missing. Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "design-system" / "components" / "bundle.css"
HEADING = re.compile(r"^/\* ===== (?P<path>\S+\.css) ===== \*/$", re.M)


def sections(text: str) -> dict[str, str]:
    marks = list(HEADING.finditer(text))
    out = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        out[m.group("path")] = text[m.end():end].strip("\n")
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[2].strip())
        return 2
    skp = Path(sys.argv[1]).resolve()
    if not (skp / "src" / "ph_composer" / "html").is_dir():
        print(f"{skp} is not a ph-composer-skp checkout (no src/ph_composer/html/)")
        return 2
    bundled = sections(BUNDLE.read_text(encoding="utf-8"))
    failed = False
    for path, body in bundled.items():
        source = skp / path
        if not source.exists():
            print(f"MISSING  {path}")
            failed = True
        elif source.read_text(encoding="utf-8").strip("\n") == body:
            print(f"same     {path}")
        else:
            print(f"CHANGED  {path}")
            failed = True
    index = skp / "src" / "ph_composer" / "html" / "index.html"
    if index.exists():
        linked = re.findall(r'<link[^>]+href="([^"]+\.css)"', index.read_text(encoding="utf-8"))
        bundled_names = {p.removeprefix("src/ph_composer/html/") for p in bundled}
        for href in linked:
            if href not in bundled_names:
                print(f"not bundled  src/ph_composer/html/{href}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
