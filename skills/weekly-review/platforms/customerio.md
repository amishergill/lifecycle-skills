# Customer.io

Read only. `E` is `/v1/environments/{environment_id}`. Get the workspace time zone from `E/metrics_timezone`.

1. `E/campaigns` (automations) and `E/newsletters` (one-time sends).
2. Automations: `E/campaigns/{id}/metrics?version=2&res=daily&start=&end=&tz=`, covering both weeks. Read `.metric` (email) and `.campaign_metrics` per channel.
3. One-time sends: `E/newsletters/{id}/metrics?period=daily`. The series starts at the first send, so pick your days by date.
4. Revenue: `E/goals/{id}/goal_refresh` with `start` and `end`, once per week.

Traps:
- The newest day is partial. End yesterday.
- Without `start`, daily metrics return 45 days.
- Journey conversions are grouped by the date the journey started, not the order date.
- Use `human_clicked`. Total click counts repeat per person: use the `unique_` figures, or ask for unique clicks from the app.
- For spam complaints or anything missing from a response, ask for the app figure.
- Take the attribution window from the goal, and do not add conversions across automations as unique orders.

Source: https://docs.customer.io/ai/mcp/get-started/, https://docs.customer.io/integrations/api/app/campaignmetrics/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
