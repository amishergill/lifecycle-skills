# Iterable

Self-hosted:
1. `get_campaigns` with `sort=-startAt`, paging back past the two weeks. Keep older Triggered and journey campaigns that are still running.
2. Recurring campaigns: `get_child_campaigns` for the actual sends.
3. `get_campaign_metrics`, one call per campaign per week, `startDateTime` (included) and `endDateTime` (excluded) in UTC, always both. 10 a minute, so pace it.

Hosted: ask with exact dates and name the metrics (up to 4 at a time). One campaign query covers 31 days at most.

Read, matching the headers returned: Total Emails Delivered, Unique Email Clicks, Unique Purchases, Revenue, Total Unsubscribes, and spam complaints. If complaints are missing, ask for the app figure.

Traps:
- "Open Rate" counts opens or clicks. Do not report it as opens.
- Unique Purchases counts buyers. Label it that way.
- Revenue is what Iterable attributed to the campaign (last touch by default), timed by when the event arrived, so late syncs move it.
- Get both weeks from the same source. Hosted filtered and pre-aggregated figures may differ from API sums.

Source: https://api.iterable.com/api-docs , https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://support.iterable.com/hc/en-us/articles/48028909774100 , https://support.iterable.com/hc/en-us/articles/213805923 , https://support.iterable.com/hc/en-us/articles/27303602165396, checked 2026-12-22.
