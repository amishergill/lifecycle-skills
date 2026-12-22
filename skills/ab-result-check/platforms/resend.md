# Resend

A test here is two broadcasts sent to two segments you split yourself. The winner is yours to work out.

1. `list-broadcasts`, then `get-broadcast` on each: confirm status `sent`, and that only the one intended thing differs (`subject`, `from`, `html`, send time, topic).
2. `get-email-metrics` with `broadcastId` set to both IDs, `dimensions` `["broadcast"]` and `startDate` on or before the first send. Without `startDate` only the last 7 days count.
3. Per version use `delivered` as sent, `unique_clicked` as clicks, plus `unsubscribed` and `complained`.
4. Orders come from the store, matched to each segment. Say which system they came from.

Traps:
- Rates come back as percentages (50.0 means 50%). Use the counts.
- Click tracking is off by default. `get-domain`: if `click_tracking` was not on with a verified tracking subdomain, a zero means not measured.
- `clicked` includes repeat clicks. Use `unique_clicked`.
- `list-broadcast-recipients` returns people's emails. Ask for totals first.

This check only reads. Sending the winning version to anyone is a new broadcast and needs its own clear yes.

Source: https://resend.com/docs/api-reference/emails/get-metrics, https://resend.com/docs/dashboard/domains/tracking, checked 2026-12-22.
