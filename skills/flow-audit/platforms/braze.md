# Braze (flows are Canvases, read only through MCP)

1. `get_canvas_list` (100 per page, from page 0), then `get_canvas_details` for each: `enabled`, `draft`, `has_post_launch_draft`, `entry_rules`, `exit_rules`, `variants`, `steps` with `next_paths`.
2. `get_canvas_data_summary` with `length` 1 to 14 days, `include_step_breakdown` and `include_variant_breakdown`. For longer periods, call back-to-back windows.

Follow `next_paths` to trace the order of steps.

If delay lengths, re-entry settings, subscription filters or a step's conditions are not in the response, ask for a screenshot from the Canvas editor. Do not assume them.

Traps:
- Conversions are credited to the last message step received and keep counting after exit.
- Re-entries count in the denominator.
- Add entries and conversions across windows, not unique counts.
- `last_edited_by` is an email address. Leave it out of the report.
- Overlap: compare the entry events and audiences of live Canvases, and check triggered campaigns from `get_campaign_list` on the same event.

Fixes are done by a person in the dashboard.

Source: https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details , https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_analytics , https://www.braze.com/docs/user_guide/messaging/messaging_fundamentals/conversion_events, checked 2026-12-22.
