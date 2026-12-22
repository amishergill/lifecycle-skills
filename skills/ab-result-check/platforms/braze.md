# Braze

1. `get_workspaces`; its `id` is the `app_group_id` for every other call.
2. `get_campaign_list`, then `get_campaign_details`: `messages` keyed by variation ID (`type: control` marks the control), `conversion_behaviors` (event and window in seconds), `first_sent`, `last_sent`.
3. `get_campaign_dataseries` with `length` 1 to 100 days. `ending_at` defaults to now, so set it for an old test.

Per variation: `delivered` as sent, `unique_clicks` as clicks, `conversions` as orders only if that conversion event is a purchase. Add `unsubscribes` and `reported_spam`.

Traps:
- Do not judge until the conversion window has closed after `last_sent` (up to 30 days, 3 days if no event was set).
- Daily unique counts summed across days can double count. Call the totals approximate, or ask for the dashboard figures.
- Rank on unique clicks or conversions. `unique_opens` includes machine opens.
- With BrazeAI optimization, ask for test-phase figures from the dashboard: the winner send and shifting splits make API totals unlike for like.
- The API returns no winner or significance. Run the check here and say so: the dashboard's "Confidence" compares each variant with the control, and its "Winner" uses adjusted pairwise chi-squared.
- Never stop or edit a live campaign to act on a result without a clear yes.

Source: https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_analytics , https://www.braze.com/docs/user_guide/messaging/ab_testing/analytics, checked 2026-12-22.
