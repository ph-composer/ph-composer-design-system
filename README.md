# PH-Composer Design System

How the [PH-Composer](https://github.com/ph-composer/ph-composer-skp) panel looks and behaves, and the brand kit around it. This is the public home for the design system: tokens, component guidelines with static previews, and the Open Floorplan mark, lockups and icons.

**Browse it:** <https://ph-composer.github.io/ph-composer-design-system/> (the gallery in [index.html](index.html)) · **Coding agents:** start at [AGENTS.md](AGENTS.md)

## What is here

| Path | What it is |
| --- | --- |
| [design-system/README.md](design-system/README.md) | The guidelines: principles, colour, type, layout, choices, feedback, words, iconography, and the sync receipts that record which commit each part matches. |
| [design-system/tokens.json](design-system/tokens.json) | Every token with a usage note. A note says whether the name is a real CSS variable in the panel or a descriptive alias for a literal in its stylesheets. |
| [design-system/tokens.css](design-system/tokens.css) | The same tokens as CSS custom properties, generated from `tokens.json`. |
| [design-system/components/](design-system/components/) | One folder per kit part: `README.md` (guidelines: what it is, the classes and calls it uses, its states) and `preview.html` (a static rendition with synthetic data). `Cover/` is the gallery cover. |
| [design-system/components/bundle.css](design-system/components/bundle.css) | A verbatim copy of the panel's shared stylesheets, the only styling the previews use. Its header names the commit it was copied from. |
| [brand/](brand/) | The brand kit, formerly `ph-composer/brand`, with its history: the mark generator, SVG/PNG/PDF exports, lockups, SketchUp icons, web favicons, QR codes, web brand tokens and [BRAND_USAGE.md](brand/BRAND_USAGE.md). |
| [tools/](tools/) | `build_gallery.py` rebuilds `index.html`; `check_bundle.py` compares `bundle.css` with a `ph-composer-skp` checkout. |

## Source of truth

The stylesheets and kit scripts in [`ph-composer-skp/src/ph_composer/html/`](https://github.com/ph-composer/ph-composer-skp/tree/main/src/ph_composer/html) are authoritative. This repository describes them; it ships no code to the extension and nothing here runs PH-Composer. When the two disagree, the repository code wins and this repository is out of date: open an issue or a pull request here.

The brand kit under `brand/` is the source of record for the mark and its exports. Product repositories vendor exact copies of the files they ship (see [brand/README.md](brand/README.md#synced-runtime-copies)).

## Keeping it current

A change to `ph-composer-skp` that touches a shared stylesheet, a kit token, type style, shared part or state is followed by a pull request here, in the same piece of work:

1. Re-copy the changed stylesheets into `design-system/components/bundle.css` and update its header, or run `python3 tools/check_bundle.py ../ph-composer-skp` to see which sections differ.
2. Update the affected `tokens.json` entries, component READMEs and previews. Keep previews static and their data synthetic.
3. Add a dated sync receipt to `design-system/README.md` naming the source commit and what changed.
4. Run `python3 tools/build_gallery.py` and check the gallery in a browser (`python3 -m http.server`, then open <http://localhost:8000>).

The full procedure, including the optional claude.ai Design System view, is in [AGENTS.md](AGENTS.md).

## Licence and marks

Content in this repository is licensed under [AGPL-3.0-or-later](LICENSE), like `ph-composer-skp`, whose stylesheets it copies. The **PH-Composer** name and the **Open Floorplan** mark are reserved for official PH-Composer releases; forks need a distinct name and icon, and third-party work may say "for PH-Composer". See [brand/BRAND_USAGE.md](brand/BRAND_USAGE.md#4-name-and-trademark-policy).

Started by [BLDGTYP, LLC](https://www.bldgtyp.com).
