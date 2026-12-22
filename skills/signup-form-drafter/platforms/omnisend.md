# Omnisend

1. `get_forms`, then `get_form_id` to copy a house form's structure.
2. `post_forms`: `name`, `displayType` (`popup`, `flyout`, `embedded`, `landingPage`, `fullscreen`), `content`. Optional `targeting`, `doubleOptIn`, `contactTags`. A new form is a draft.
3. Send all three button presets (primary, secondary, tertiary) and all five text presets (heading_large, heading_medium, heading_small, paragraph, footnote), even if unused. Missing ones return 400.
4. `post_forms_form_id_render` to preview.
5. Enable only after a clear yes.

Report: `get_forms_form_id_report` with `createdAtFrom` and `createdAtTo` gives views, interactions, submits and signups. No revenue figure.
