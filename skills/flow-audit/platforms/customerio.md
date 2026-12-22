# Customer.io

A flow is an automation (API name: campaigns). Read with `cio_read_api`; `E` is `/v1/environments/{environment_id}`.

Read: `E/campaigns`, then `E/campaigns/{id}`, plus `/validate` (bad Liquid), `/action_status`, `/versions` and `actions/{id}/variables`. Numbers: `E/campaigns/{id}/metrics?version=2&res=daily&start=&end=&tz=`.

| Look for | In the data |
|---|---|
| Reaches opted-out people | `send_to_unsubscribed` true on a send action or the automation |
| Step not sending | `sending_state`: `automatic` sends, `draft` waits for manual review, `off` sends nothing |
| Wrong sender | `from_identity_id`, `reply_to_identity_id` on each send |
| No measurement | `tracked` false, or no goal |
| Purchase ends it | exit conditions. A goal alone never removes anyone |

Traps:
- Without `start`, daily metrics return 45 days. Always set the range.
- Each automation counts its own conversions. Never add them up as unique orders.
- Automation metrics give counts, not revenue. Revenue comes from a goal.
- `human_opened` and `human_clicked` leave out machine activity. Use them.

Changes need their own yes. Editing a live flow goes through its draft, and publishing needs `write:live`.

Source: https://docs.customer.io/ai/mcp/get-started/, https://docs.customer.io/messaging/send/automations/conversions/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
