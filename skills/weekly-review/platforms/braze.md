# Braze

Use one `ending_at` for every call.

1. `get_workspaces`, then `get_campaign_list` with `sort_direction: desc` (100 per page).
2. `get_campaign_details` on each; keep those whose `first_sent` to `last_sent` touches either week.
3. `get_campaign_dataseries` with `length` 14, split the days into two weeks.
4. Canvases: `get_canvas_list`, then `get_canvas_data_summary` with `length` 7 for each week.
5. Store revenue: one `get_revenue_series` call (these share 1,000 requests an hour).

Fields: `delivered` as sent, `unique_clicks`, `conversions` (name the event and window), `revenue`, `unsubscribes`, `reported_spam`.

Traps:
- `conversions` is dated by conversion, `conversions_by_send_time` by send. Use one for both weeks and say which.
- Campaign revenue is attributed; the revenue series is all revenue. Do not add campaign and Canvas revenue into a total: one purchase can count in both.
- Summed daily unique counts are approximate.
- Days follow the company time zone. If a campaign total near midnight differs from the dashboard, say so.

Source: https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_analytics , https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_analytics , https://www.braze.com/docs/api/api_limits, checked 2026-12-22.
