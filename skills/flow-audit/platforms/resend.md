# Resend

A flow is an automation. `get-automation` with no ID lists them; with an ID it returns the steps and how they connect. Then `get-template` for each send step, and `get-automation-runs` (add `runId` for step results).

| Look for | In the data |
|---|---|
| No way to unsubscribe | template lacks `{{{RESEND_UNSUBSCRIBE_URL}}}` |
| Old or unpublished email | template `published_at` empty, or `has_unpublished_versions` true (live sends use the published version) |
| Purchase does not end it | no `wait_for_event` or condition on a purchase before the next send |
| Two flows, one person | two enabled automations with the same trigger event |
| Re-entry | no `skip_repeats` step |
| Click split too early | a condition that looks for a click with no `wait_for_event` or delay after the send |
| Broken or stalled | runs `failed`, `skipped` or `quota_exceeded`, with their reason |

Numbers: report run counts by status. Runs have no date filter, so page through and filter by `started_at`. For step counts, read a sample of runs and say it is a sample. Do not state clicks, orders or revenue per flow from these; ask for them from the dashboard or store.

An enabled automation cannot be edited. Disabling it cancels runs at their next step, so say that and get a yes first. `retry-automation-run` can send email: it needs a yes too.

Source: https://resend.com/docs/dashboard/automations/steps, https://resend.com/docs/dashboard/automations/runs, https://resend.com/docs/api-reference/automations/update-automation, checked 2026-12-22.
