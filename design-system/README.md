# PH-Composer

PH-Composer is a free, open-source SketchUp extension for authoring Phius passive building models. Its panel is one HTML page inside a SketchUp dialog, written as plain scripts for Chromium 88. This system records how that panel looks and behaves, so every screen reads as one application.

## Principles

- **Design for the consultant using the tool.** Each change makes the next step obvious, keeps the work surface still, and removes words and controls the user does not need.
- **Geometry first, then action.** The user selects geometry and then chooses what to do to it, one attribute at a time. A modal tool is the secondary route.
- **Simple and consistent beats clever.** A pattern that only works for one feature's data is a defect in the kit.
- **Quiet at rest.** The first state shows the minimum needed to begin. Tools appear with a selection or on hover; persistent state (a pressed toggle, a filter, a check) stays visible.

## Colour

The panel is white, with one teal and one red, each with one job.

- `interaction-highlight` is selection and interaction: the active tab, a pressed control, a chosen setting, the one primary button. `interaction-highlight-tint` fills what is chosen or hovered; `interaction-highlight-soft` fills a checked table row.
- `drawing-highlight` is the pointer and keyboard focus inside a drawing: hover outlines, insertion previews, drop targets. It never means selected.
- `warning-ink` on `warning-surface` means not finished or refused: a missing choice's amber "?", a flagged cell, a blocked export line, a warning notice.
- `red` is for destructive actions, invalid entries and failed requests only.
- One cool neutral ramp serves every page. `ink` is all text. `muted` is for counts, captions, field labels and hints, `muted-faint` for disabled text and placeholders, and `icon-ink` for glyphs at rest. `line` is for rules and frames, `line-strong` for the resting border of a field, button or bubble. `surface-alt` fills the table header, a tree's group rows and disabled controls.
- Face types and boundary conditions carry the colour the SketchUp viewport's Colour-by draws: a chip takes a light tint of honeybee's display hue (`chip-outdoors`, `chip-ground` and the rest). Their words still say it without colour.
- Building-Segment and Level colours are optional and user-defined per Model. They paint their chips with a contrast-aware label (the chevron stays the default dark one) and are never global tokens. An Assembly chip takes its Assembly's colour, and a dark one takes a light label and light chevron. Other choices stay on `neutral-chip-fill`: colour must mean something.
- The row under the pointer takes `row-hover-wash` over every cell, never a single cell's tint.

Never carry state in colour alone: a pressed control also changes its icon or label, a filtered column swaps its glyph, and an unfinished cell reads "?".

**CSS variables and aliases.** A token whose usage says "CSS variable" is a real variable in `base.css` `:root`, which now holds one set of values for the panel, its dialogs and the two separate windows; `.phc-workspace` only adds `--accent`. A token marked "Descriptive alias" names a literal in a stylesheet; the code has no variable of that name. Per-element variables (`--category-fill`, `--category-ink`, `--choice-chevron`, `--col-actions-width`, `--row-actions-width`) are set by scripts or screens and are not tokens.

## Type

One family, the system sans (`--font-sans`), on a five-step scale of CSS variables: `--text-xs` 11, `--text-sm` 12, `--text-md` 13, `--text-lg` 15, `--text-xl` 20. The live workspace is **13px** (`workspace`): controls, table cells, notices. The standalone page body is **14px** (`body`) and appears only outside the workspace. `page-title` (20/600) appears once per pane and titles every dialog. `section-title` (15/600) is the default h2. `control` (12) is for chips, the tooltip, selection-bar labels and library group headings (600, sentence case); `label` (12/500, muted) for field labels; `meta` (11) for the required marker and row markers. Nothing is set in uppercase. Table numerals are tabular. A header that names a unit lets its cells hold bare numbers. Quantity symbols set their subscript as type, in headers, forms and the U-Values audit: U<sub>w</sub>, U<sub>f</sub>, ψ<sub>install</sub> (`dom.symbolText`), while words that only start with U, such as Used or U-value, stay plain.

## Layout

- **Page frame.** Every pane opens with `ui.pageHeader`: title, secondary actions, then the one filled primary action at the right. No count and no caption: the count lives in the control row. Authoring tools group in a header `.phc-toolbar`. Everything is inset by `page-gutter`.
- **One work surface per pane.** A generic inspector (`inspector-width`) may stand beside it for the current tool, selection or record; a pane whose work surface must not change width either keeps that column always standing or has none.
- **Zones / Faces** has one full-width table and no inspector. Column headers carry its view controls: sort, Show filter and Colour-by in each column's menu and palette toggle, and per-value paint icons in the Type, Boundary and Assembly menus. These column-scoped controls supersede the old global inspector, legend strip and paint picker. Checked Faces are edited from the floating selection bar. Zone creation stays in SketchUp's context menu.
- **Column headers with actions** have two aligned bands: a 26px label row and a 24px action row, on `surface-alt`. Every column reserves the lower band; a table with no header actions drops it. Header actions show on header hover or focus; a pressed Colour-by toggle, an active paint intent or a filtered column stays visible at rest.
- **Columns align by what their cells hold.** Text and chips sit left, numbers right with tabular numerals, and a heading follows its cells. A table sits in one `line` frame with `radius-md` corners. When it is wider than the panel, its frame shows an edge shade and scrolls sideways inside itself; the page never does. A pane whose rows carry several row actions reserves the same Actions width on every tab, so columns line up across subtabs.
- **Rows.** A checkbox heads each row's Actions cell; checked rows fill with `interaction-highlight-soft`, and while any row is checked every box shows. Row icons stay quiet until the row is hovered or focused.
- **Tables are quiet:** a hairline under each row, column separators only in the header, and in a tree a firmer heading row for each group.
- **Peer jobs use subtabs**, one surface at a time. **Toolbars** are compact outlined icon groups; occasional actions go in the overflow menu, destructive ones last.

## Choices

Editable choices are 24px pill chips (`radius-pill`) with an inset chevron. A dark Segment or Level colour takes a light label and keeps the default chevron; a dark Assembly colour takes a light label and the light chevron. Read-only chips keep the same width, height and colour and show a hatch and lock. A missing required choice is an amber "?" on its own cell. Level "Not set" is a valid, neutral value. A legacy or missing Building-Segment or Level is never typed in as text: its read-only pill opens explicit adoption.

**Manage Building-Segments and Manage Levels** use the shared modal: staged rows with name, optional colour, uses and Merge / Delete; removal asks for a replacement (Levels may clear to Not set); Segments also choose the Model default. Cancel and the close never write; Save commits once and closes.

## Feedback

- One floating notice, under the tab row, as wide as its message. Success fades by itself after about three seconds, held while the pointer or focus is on it. Information fades on the next interaction and never blocks the control under it. Warnings and errors stay until dismissed.
- Hints are app tooltips (`ui.tooltip`), never native `title` attributes or SVG titles; controls keep their `aria-label`.
- Why an action is unavailable opens in a bubble beside it, from an alert icon (`ui.reasonButton`), never a page notice or a distant footer.
- Every dialog has the same top-right close, which does what Escape and its Cancel do, and returns focus to what opened it. The footer runs Cancel, then a commit named by its consequence; a dialog whose actions apply at once ends with Done.
- Editing one value opens a small bubble: Enter or leaving applies; invalid or refused drafts stay editable. The Window dimension and default installation-depth editors restore the accepted value and close on the first Escape.
- An empty screen names the next step. Export states what is left, once per cause, with a way back to each gap.

## Words

Show glossary words, never internal codes or record ids. honeybee's face types and boundary conditions appear by their labels: Wall, Roof or ceiling, Floor, Air boundary; Outdoors, Ground, To neighbour, Surface, Attached zone. Control labels start with a capital. Name a missing thing by what the user must do ("Set Wall 2 boundary").

## Iconography

Thin, round-capped outline glyphs from the Lucide set, 16px in rows and header actions and 18px in toolbars, drawn in `icon-ink` at rest and in teal or white when pressed or filtered. Swatches say what they stand for: a Material or Glazing is a filled square, a Frame its colour as a band round an open white centre, edged by a hairline inside and out, so a frame never reads as a checkbox. Checkboxes are 16px with the teal accent everywhere. Every icon button has an accessible name that says what it does to what ("Locate Zone A"), shown as its app tooltip.

## Components

Static renditions of fifteen kit parts follow, styled by the panel's own stylesheets (`components/bundle.css`) under the `phc-workspace live-panel` scope. `components/bundle.js` is only the gallery's adapter: it declares an empty `window.PhComposer` so this page's preview contract is met, and ships none of the kit. The parts: the page header, subtabs, a generic inspector, a toolbar, setting choices, the table (synthetic Zone and Face rows), the library sidebar, the notice, the record form, the Export readiness list, the floating selection bar, the column menu, choice-chip states, the app tooltip and the managed-option modal. They are markup only: the live kit's scripts, host actions and Undo do not run here, and hover is drawn as a fixed state where shown. Every name, value and colour in them is synthetic. The live kit is plain script under `src/ph_composer/html/`.

## Source and limits

Repository CSS is authoritative; this system is a reading aid and changes no shipping code.

- **Source:** `ph-composer/ph-composer-skp` (formerly `bldgtyp/ph-composer`) `main@6d06ff498e68a485ff250fd1bb019cb58d520549`, captured 2026-11-10: `base.css`, `overlay.css`, `shell.css`, `table.css`, `features/zones/zones.css`, `library/library.css`, the scripts `dom.js`, `table.js`, `face_words.js`, `zone_options.js`, `zone_cells.js`, `option_dialog.js`, `column_menu.js`, `view_controls.js`, `icons.js`, `features/zones/overview.js`, `library/sidebar.js`, `selection_bar.js`, `page_header.js`, `record_form.js`, and the accepted patterns in `.agents/skills/ph-composer-ui-polish/references/patterns.md`.
- **Stylesheet:** `components/bundle.css` is those six stylesheets copied verbatim, in `index.html` link order (base, overlay, shell, table, zones, library). The drawing and feature styles (`drawing_dimensions.css`, `assembly.css`, `windows.css`, `thermal_bridges.css`) are excluded.
- **Verified beyond the extract:** `features/zones/assembly_assignment.js` lines 114–125 (`paintColor`: Assembly fill, and white ink with the light chevron below luma 140) and `overlay.js` line 360 (the tooltip is `element("div", "row-tooltip")`, hidden, `role="tooltip"`, id `phc-tooltip-` plus a sequence, added to `aria-describedby` alongside existing descriptions). `zone_options.js` `paint()` sets only `--category-fill` and `--category-ink`, so Segment and Level chips keep the default chevron.
- **Markup:** eleven previews keep their 2026-10-05 markup. Toolbar, Managed options dialog, Library sidebar and Tooltip were revised on 2026-11-10 to the live kit's current markup. All fifteen were rendered against the new stylesheet and compared with the old before this sync was published.
- **Gallery adapter:** `components/bundle.js` is a six-line script with the `@ds-bundle` header, namespace `PhComposer`, no components, and `window.PhComposer = Object.freeze({ staticRenditions: true })`. It loads nothing and runs no PH-Composer code.
- **Static frame overrides:** previews reset the workspace's full-height flex frame, and set dialogs, bubbles and tooltips to `position: relative` so they sit in the card rather than over it.
- The panel has no dark theme and ships no font files. The type scale, the radius scale, `page-gutter`, `control-height` and `shadow-float` are CSS variables; the other spacing and shadow tokens are descriptive aliases read out of the stylesheets.

### Repository import · 2026-12-07

Moved into the public repository `ph-composer/ph-composer-design-system` from the claude.ai Design System artifact (version 1796679092-4ccb, last saved 2026-12-05), unchanged except that the page-generated `api/` cards, `manifest.json` and this README's generated "Consuming" and "Index" sections were left out. `tools/check_bundle.py` against `ph-composer-skp` `main@f8eea8ec` (2026-12-07) reports `base.css`, `overlay.css`, `table.css`, `source_cards.css` and `library/library.css` changed since the last sync: the brand re-skin (`BR-03`, teal to espresso) has landed on `main` and is not yet reflected here. That re-sync is `BR-04`.

### Sync receipt · 2026-11-27

Synced to `fix/phase-07-hold2-findings@0e61dfa5` (ph-composer/ph-composer-skp#604, the Phase 7 hold 2 findings), ahead of its merge, covering the kit behaviour it changes. `components/bundle.css` checked against the eight stylesheets it bundles on that commit and unchanged: every section matches byte for byte. `html/line_groups/line_groups.css` changed (Make and its reason icon now wrap as one unit, `.line-group-bar-make`), but it is a feature screen, not in the bundle. Changed:

- Record form: `ReplacementForm` lists the owner's uses and then each feature's contributed ones (`contributeUsage(section, usage(state, id, choice))`, several per section, combined), each worded for the replacement the select keeps; its explanation names the owner's uses only while the owner reports some.
- Colour picker: `ColorForm` compares a stored colour in lower case, so an untouched upper-case colour is no draft and closes on an outside click.
- Tokens, previews and markup unchanged.

### Sync receipt · 2026-11-24

Synced to `main@d292f45a` (ph-composer/ph-composer-skp#570, P4-07, the Hot Water subtab), covering the kit behaviour it changed. `components/bundle.css` checked against the eight stylesheets it bundles on that commit and unchanged: every section matches byte for byte. Changed:

- Table: an Inventory's `readOnly(cell)` (a cell drawn but closed to edits) and the `percent` quantity for a fraction shown as a percentage.
- Record form: `ReplacementForm`'s `allowClear` as a function of the record.
- Export readiness: a group is one cause per export section, so one Locate names one kind of record.
- Tokens, previews and markup unchanged.

### Sync receipt · 2026-11-10

Synced to `main@6d06ff4` (full hash above), after the Spaces UI/UX refinement (ph-composer/ph-composer-skp#426, PRs #427 to #434). Nine earlier PRs (#380, #384, #386, #394, #395, #399, #400, #402, #405) had changed the six stylesheets since 2026-11-04 without a sync; this one covers them too. Changed:

- `components/bundle.css` rebuilt from the six current stylesheets: a disabled-with-reason icon button (`aria-disabled`), the control row's icon menus, the colour wheel ending the option swatches, the library sidebar's title row, and those PRs' other styling.
- Toolbar: guide and preview add the table control row (Collapse all / Expand all toggle, Columns, Colour by pressed, Labels held back, Spaces view settings).
- Managed options dialog and Library sidebar: previews and guides follow the live markup (hex above the swatches, the colour wheel at the row's end, Add as a small button; Library setup as an icon on the title row).
- Tooltip: preview columns widened to the tip's 320px maximum.
- Tokens unchanged: no CSS variable changed in `base.css` since 2026-11-04.
- Previews: all fifteen rendered against both stylesheets and compared pixel by pixel; the eleven left unchanged show only small spacing shifts (Table, Column menu) or none.

### Sync receipt · 2026-11-04

Synced to `main@2a49f91` (full hash above), after the whole-app visual polish: ph-composer/ph-composer-skp#337 and #339. Changed:

- `components/bundle.css` rebuilt from the six current stylesheets.
- `tokens.json`: one cool neutral ramp, so `muted` #5d6b73 and `line` #e1e6e9 hold for every page. The old shell and workspace re-scoping is gone, and with it the `workspace-text` alias. New CSS variables `muted-faint`, `icon-ink`, `surface-alt`, `line-strong` and `amber`. `muted-strong` is #46565e and `interaction-highlight-soft` #e3eff1. The aliases `table-header-fill`, `tree-heading-fill` and `disabled-ink` became `surface-alt` and `muted-faint`, and `table-rule` is #edf0f2. Type now follows the `--text-*` scale: `label` is 12/500, `caption` (uppercase) is gone and `meta` (11) is added. Radii are the four-step variable scale (5, 7, 10, pill), replacing seven literals. `control-height` (30px) is a variable and covers buttons, fields, pills and icon buttons. Header bands are 26 + 24px. The shadow family is `shadow-float` plus three literals.
- README: colour, type, layout, choices and iconography updated to match; this section replaces the 2026-10-05 source line.
- Previews: markup unchanged, re-rendered against the new stylesheet and checked.

### Sync receipt · 2026-10-05

Correction, same day: added the gallery adapter `components/bundle.js` so the previews render; Segment and Level examples keep the default chevron (no light-chevron override); Assembly chips follow `paintColor`; tooltip markup confirmed from `overlay.js`.

Synced to `main@4f51621` (full hash above). Changed:

- `components/bundle.css` rebuilt from the six current stylesheets: header action bands, persistent header states, row checks and quiet row actions, read-only chip hatch and lock, choice chevrons, selection bar, column menu, managed-option dialog.
- `tokens.json`: added `interaction-highlight-soft` and descriptive aliases `workspace-text`, `table-rule`, `table-header-fill`, `tree-heading-fill`, `neutral-chip-fill`, `disabled-ink` and `tooltip-surface`; every colour usage now says whether it is a CSS variable or an alias; type split into `workspace` 13px and standalone `body` 14px, unverifiable `metric` removed; spacing, radius and new shadow families reconciled; `meta` updated.
- README corrected: Zones / Faces has no inspector; column-scoped controls, choice states, app tooltips and managed options added; this section replaces the stale `a946bb5` provenance and "Not synced" wording.
- Previews: the ten existing parts refreshed (native `title` hints and outdated inline styles removed; Table now shows Zone/Face rows with Segment/Level chips; Inspector made generic; Toolbar rebuilt on `.phc-toolbar`); five parts added: SelectionBar, ColumnMenu, ChoiceChip, Tooltip, ManagedOptionsDialog.

### Shared value-bubble sync · 2026-10-07

Behavior reference synced from bldgtyp/ph-composer main@c82a9458ad8fcf026284fd48a874c2a491be5665, merged PR #94. The shared unit_field.ValueBubble in unit_field.js now owns Enter, blur and outside-close commits, retained invalid/refused drafts, accepted values, focus and disposal. Features supply the value, field descriptor, apply callback and authoritative busy/active guards. Window dimensions dispose their field on close; default installation depth reuses its field. Accepted callbacks from an old or disposed draft are ignored.

Existing first-Escape cancellation is preserved in both editors. The Window dimension editor retains Cancel edit and band actions. No styles or rendered markup changed: the six stylesheets in components/bundle.css are unchanged from the 2026-10-05 sync, as are the fifteen static gallery parts and tokens. This artifact remains a static reading aid; guarded commands, host actions and Undo run only in the live panel.

Verified: full offline gate, coverage, all browser widths, independent architecture/UI review and fresh normal SketchUp 26.1.188 native GH47 acceptance. Both editors committed and canceled through native controls; Undo restored the synthetic model. Repository receipt: planning/archive/single-value-bubble.md.
