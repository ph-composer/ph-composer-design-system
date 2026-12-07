"""The brand palette, read from design-system/tokens.json.

The mark generator and the export kit take their colours from here, so tokens.json is
the one place a brand colour is defined. Aliases ("{phc-green}") are followed. Standard
library only.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

TOKENS = Path(__file__).resolve().parents[2] / "design-system" / "tokens.json"
_ALIAS = re.compile(r"^\{([A-Za-z0-9][A-Za-z0-9_.-]*)\}$")


def _colours() -> dict[str, str]:
    data = json.loads(TOKENS.read_text(encoding="utf-8"))
    raw = {}
    for entry in data["color"]["tokens"]:
        value = entry["value"]
        raw[entry["name"]] = (
            value if isinstance(value, str) else next(iter(value.values()))
        )
    out = {}
    for name, value in raw.items():
        seen = {name}
        while m := _ALIAS.match(value):
            ref = m.group(1)
            if ref in seen or ref not in raw:
                raise ValueError(
                    f"tokens.json: {name} aliases a missing or circular token {ref!r}"
                )
            seen.add(ref)
            value = raw[ref]
        out[name] = value.lower()
    return out


COLOURS = _colours()


def colour(name: str) -> str:
    """Return a token's hex value, such as colour("phc-espresso") -> "#33261d"."""
    return COLOURS[name]


ESPRESSO = colour("phc-espresso")
MONO_INK = colour("phc-mono")
MAPLE = colour("phc-maple")
MAPLE_DEEP = colour("phc-maple-deep")
WARM_WHITE = colour("phc-white")
GREEN = colour("phc-green")
ORANGE = colour("phc-orange")
ORANGE_TEXT = colour("phc-orange-text")
BLUE = colour("phc-blue")
BLUE_TEXT = colour("phc-blue-text")
INK_MUTED = colour("phc-ink-muted")
