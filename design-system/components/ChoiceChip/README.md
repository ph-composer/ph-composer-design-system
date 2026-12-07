A choice cell drawn as a 24px chip that fills its cell, editable or read only.

Editable: `select.phc-enum-cell` (table.css), `radius-pill`, 12px text, the native select with `appearance: none` and the shared inset chevron (`background-image: var(--choice-chevron, var(--choice-chevron-dark))`, 16px at right 8px). Fill comes from `--category-fill`, else `neutral-chip-fill`; label colour from `--category-ink`, else inherited.

Who sets what:
- Face types and boundaries: `face_words.paintFill()` sets `--category-fill` to a light tint; ink label, dark chevron.
- Building-Segment and Level: `zone_options.paint()` sets `--category-fill` to the Model's own colour and `--category-ink` to #111111 or #FFFFFF by relative luminance, and nothing else. A dark Segment or Level keeps the default dark chevron beside its light label.
- Assembly: `paintColor()` in `features/zones/assembly_assignment.js` sets `--category-fill` to the Assembly's colour; when its luma (0.299 R + 0.587 G + 0.114 B) is under 140 it also sets `--category-ink: #fff` and `--choice-chevron: var(--choice-chevron-light)`. An Assembly without a valid colour stays neutral.

Level "Not set" is a valid, neutral value. A missing required choice is flagged on its cell (`td.is-flagged`): amber, reading "?", with an accessible name saying what to set. Read only: `span.phc-enum-pill` keeps the same width, height and colour, with a quiet hatch and lock instead of the chevron, and its tooltip says it is read only. A legacy or missing Segment/Level is a read-only `button.phc-enum-pill.phc-zone-adoption` that opens explicit adoption; category text is never accepted as an assignment. User-defined colours are data, not tokens. All values shown are synthetic.
