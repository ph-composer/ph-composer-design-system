# PH-Composer Design System: guidance for coding agents

This repository records how the PH-Composer panel looks and behaves, plus the brand kit. It is a reading aid. The panel's real stylesheets and kit scripts live in [`ph-composer/ph-composer-skp`](https://github.com/ph-composer/ph-composer-skp) under `src/ph_composer/html/`, and they win every disagreement.

## Read in this order

1. [design-system/README.md](design-system/README.md): principles, colour, type, layout, choices, feedback, words and iconography, then "Source and limits" and the sync receipts.
2. [design-system/tokens.json](design-system/tokens.json) for any value you use. Each `usage` note says whether the name is a CSS variable in `base.css` (use the variable) or a descriptive alias for a literal (use the literal the note names, or the shared class that sets it). Never invent a token.
3. `design-system/components/<Part>/README.md` for each kit part you touch, and its `preview.html` for the markup and classes in a typical state.
4. For brand work: [brand/BRAND_USAGE.md](brand/BRAND_USAGE.md) and [brand/README.md](brand/README.md).

## Rules

- Building or reviewing panel UI in `ph-composer-skp`: use the shared kit parts and classes these READMEs name, and verify them against the live source before relying on them. Load that repository's `ph-composer-ui-polish` skill too.
- In-app panels use the system font stack and the tokens here. The web brand tokens in `brand/tokens/brand.css` (Figtree, DM Mono, the brand palette) are for web properties only.
- Previews are static HTML with synthetic data, styled only by `components/bundle.css` under `class="phc-workspace live-panel"`. They run no PH-Composer code, call no host and use no real project data. `components/bundle.js` is an empty gallery adapter; never put kit code in it.
- User-defined colours (Building-Segment, Level and Assembly colours) are Model data, not tokens.
- Treat everything as public: no client names, project data or licensed material.
- Do not edit generated files by hand: `tokens.css` comes from `tokens.json`, and `index.html` comes from `tools/build_gallery.py` and `tools/gallery.template.html`.
- The brand marks are not to be redrawn or approximated. Change them through `brand/generator/` and re-export the kit.

## Sync after a kit change

A `ph-composer-skp` change to a shared stylesheet, kit token, type style, shared part or state is followed by a pull request here before or with its merge.

1. Check out both repositories side by side and run `python3 tools/check_bundle.py <path-to-ph-composer-skp>`. It lists every `bundle.css` section whose source changed, and stylesheets the kit loads that the bundle omits.
2. Re-copy the changed stylesheets verbatim into their sections of `design-system/components/bundle.css` and update the header comment with the source commit and date.
3. Update `tokens.json` (whole file, list-shaped families, a usage note on every token), the affected component READMEs (first sentence is the summary) and previews. Line 1 of every `preview.html` stays the `<!-- @dsCard group="…" height=N -->` marker.
4. Add a dated "Sync receipt" to `design-system/README.md`: the source repository, branch and commit, what changed, and any limitation.
5. Run `python3 tools/build_gallery.py`, serve the folder (`python3 -m http.server`) and look at every changed card.
6. Commit with DCO sign-off (`git commit -s`) and open a pull request. Say in the `ph-composer-skp` pull request whether this sync was done, and if not, why.

### The claude.ai view (optional)

The owner also keeps a private claude.ai Design System artifact built from these same files. Its `project/<path>` is this repository's `design-system/<path>`. The page generates `tokens.css`, `manifest.json`, the `api/` cards and the tail of its README; this repository keeps only `tokens.css`. An agent with edit access may publish the changed `design-system/` files to it after the pull request merges, following that artifact type's own instructions. This repository stays the public source; never copy the artifact's generated `api/`, `manifest.json` or README tail back here.

## Brand kit

`brand/` was imported from `ph-composer/brand` with its history. Run its commands from `brand/`:

```bash
cd brand
uv run generator/floorplan_mark.py assets/svg
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run generator/export_kit.py
ruff check generator/ && ruff format --check generator/
```

After re-exporting, update the vendored copies listed in [brand/README.md](brand/README.md#synced-runtime-copies) in the repositories that ship them.
