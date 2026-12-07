#!/usr/bin/env python3
"""Compare design-system/components/bundle.css with a ph-composer-skp checkout.

    python3 tools/check_bundle.py ../ph-composer-skp

bundle.css is a verbatim copy of the panel's shared stylesheets, one section per file,
each opened by a line of the form `/* ===== src/ph_composer/html/<file>.css ===== */`.
This prints, for each section, whether it matches the checkout's file byte for byte,
then lists stylesheets that the checkout's index.html links but the bundle leaves out
(feature and drawing styles are left out on purpose), and finally checks every custom
property in base.css :root against design-system/tokens.json (aliases resolved). Exit
status 1 when a bundled section differs, its source is missing, or a token disagrees.
Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_tokens import load, resolved

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "design-system" / "components" / "bundle.css"
HEADING = re.compile(r"^/\* ===== (?P<path>\S+\.css) ===== \*/$", re.MULTILINE)


def sections(text: str) -> dict[str, str]:
    marks = list(HEADING.finditer(text))
    out = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        out[m.group("path")] = text[m.end() : end].strip("\n")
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
        linked = re.findall(
            r'<link[^>]+href="([^"]+\.css)"', index.read_text(encoding="utf-8")
        )
        bundled_names = {p.removeprefix("src/ph_composer/html/") for p in bundled}
        for href in linked:
            if href not in bundled_names:
                print(f"not bundled  src/ph_composer/html/{href}")
    failed = check_tokens(skp) or failed
    return 1 if failed else 0


def check_tokens(skp: Path) -> bool:
    base = (skp / "src" / "ph_composer" / "html" / "base.css").read_text(
        encoding="utf-8"
    )
    root = re.search(r":root\s*\{(.*?)\n\}", base, re.DOTALL)
    declared = (
        dict(re.findall(r"--([\w-]+):\s*([^;]+);", root.group(1))) if root else {}
    )
    tokens = load()
    values = resolved(tokens)
    for key, stack in tokens.get("type", {}).get("families", {}).items():
        values[f"font-{key}"] = ("type", stack, None)
    failed = False
    for name, value in declared.items():
        value = value.strip()
        if value.startswith("url("):
            continue
        if name not in values:
            print(f"token missing  --{name}: {value}")
            failed = True
        elif (
            values[name][1].lower() != expand(value).lower()
            and values[name][1].lower() != value.lower()
        ):
            print(
                f"token differs  --{name}: base.css {value}, tokens.json {values[name][1]}"
            )
            failed = True
    if not failed:
        print(f"tokens   {len(declared)} base.css :root properties match tokens.json")
    return failed


def expand(value: str) -> str:
    """#fff -> #ffffff, so a short hex compares with its long form."""
    m = re.fullmatch(r"#([0-9a-fA-F]{3})", value)
    return "#" + "".join(ch * 2 for ch in m.group(1)) if m else value


if __name__ == "__main__":
    sys.exit(main())
