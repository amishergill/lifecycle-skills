# Resend

1. `get-email-metrics` once per week: `startDate`, `endDate`, `timezone` (default UTC), `dimensions` `["period"]`, `granularity` `daily`.
2. The same two ranges with `dimensions` `["broadcast"]` for per-campaign figures.
3. `get-automation` and `get-automation-runs` for flow health: run counts by status.
4. `get-usage` for quota and `list-suppressions` for new bounces and complaints.

Counts: `sent`, `delivered`, `unique_clicked`, `unsubscribed`, `complained`, `bounced`. The answer is formatted text: read the labels.

Traps:
- Totals include transactional mail unless filtered. Say so, and compare campaigns by broadcast.
- Check `get-domain` for click tracking. Off means not measured, not zero.
- Data is kept 30 days on Free, Pro and Scale. Save each week's numbers.
- Orders and revenue are not here. Take them from the store and name it.
- Per-flow clicks: ask for the dashboard figures.
- A quota error stops sends and they are not queued. Put it under action today.

Source: https://resend.com/docs/api-reference/emails/get-metrics, https://resend.com/docs/knowledge-base/account-quotas-and-limits, https://resend.com/pricing, checked 2026-12-22.
