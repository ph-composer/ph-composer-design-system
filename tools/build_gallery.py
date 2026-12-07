#!/usr/bin/env python3
"""Write index.html, the public gallery of the PH-Composer design system.

Run from the repository root after any change under design-system/:

    python3 tools/build_gallery.py

The page lists every component folder under design-system/components/ (Cover first),
reads each preview's @dsCard marker for its group, height and width, and frames the
static preview with tokens.css and components/bundle.css loaded, as the Design System
gallery does. It runs no PH-Composer code. Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_tokens import resolved

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = ROOT / "design-system"
COMPONENTS = SYSTEM / "components"
MARKER = re.compile(r"<!--\s*@dsCard(?P<attrs>.*?)-->")
ATTR = re.compile(r'(\w+)=(?:"([^"]*)"|(\d+))')


def card(folder: Path) -> dict:
    preview = (folder / "preview.html").read_text(encoding="utf-8")
    first = preview.splitlines()[0] if preview else ""
    match = MARKER.search(first)
    attrs = {}
    if match:
        for key, quoted, number in ATTR.findall(match.group("attrs")):
            attrs[key] = quoted if quoted else int(number)
    readme = folder / "README.md"
    summary = ""
    if readme.exists():
        text = readme.read_text(encoding="utf-8").strip()
        summary = text.split("\n\n", 1)[0].replace("\n", " ")
    return {
        "name": folder.name,
        "group": attrs.get("group", ""),
        "subtitle": attrs.get("subtitle", ""),
        "height": int(attrs.get("height", 240)),
        "width": int(attrs.get("width", 960)),
        "summary": summary,
    }


def main() -> None:
    folders = sorted(p for p in COMPONENTS.iterdir() if (p / "preview.html").exists())
    cards = [card(p) for p in folders if p.name != "Cover"]
    cards.sort(key=lambda c: (c["group"], c["name"]))
    cover = (
        card(COMPONENTS / "Cover")
        if (COMPONENTS / "Cover" / "preview.html").exists()
        else None
    )
    tokens = json.loads((SYSTEM / "tokens.json").read_text(encoding="utf-8"))
    values = resolved(tokens)
    colours = [
        {"name": n, "value": v[1], "alias": v[2] or "", "usage": usage}
        for n, v, usage in (
            (t["name"], values[t["name"]], t.get("usage", ""))
            for t in tokens.get("color", {}).get("tokens", [])
        )
    ]
    template = (ROOT / "tools" / "gallery.template.html").read_text(encoding="utf-8")
    data = json.dumps(
        {"cover": cover, "cards": cards, "colours": colours}, ensure_ascii=False
    )
    page = template.replace("/*__DATA__*/null", data.replace("</", "<\\/"))
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(cards)} components, {len(colours)} colour tokens")


if __name__ == "__main__":
    main()
