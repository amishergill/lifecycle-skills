# Customer.io

A flow is an automation (API name: campaigns). Name the account and workspace back before writing, and dry run each write. `E` is `/v1/environments/{environment_id}`.

Before creating: GET `E/campaigns` for flows on the same trigger.

1. `cio_write_api` POST `E/campaigns`. List first before retrying a create.
2. POST `E/campaigns/{id}/draft`, then PUT `E/campaigns/{id}/draft` with `recipients`, `add_actions`, `edges`.
3. PUT `E/campaigns/{id}` with `update_type` `exit_conditions` (`global_exit_conditions`), so a purchase ends the flow. Name goes under `update_type` `main`.
4. Read it back and check each send: sender, `send_to_unsubscribed` false, `sending_state`, `tracked`.

Traps:
- `edges` replaces the whole graph. Send all of them.
- Goals measure; they never remove people.
- Unknown fields are rejected (422), and a field under the wrong `update_type` can be ignored without an error.
- 409 `campaign_draft_open` or `live_message_requires_draft`: edit the draft, not the live flow.
- Deleting an automation also removes its reporting history. Never do it.

Publishing and starting need `write:live` and a named yes. Without that, hand over the draft.

Source: https://docs.customer.io/ai/mcp/get-started/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
