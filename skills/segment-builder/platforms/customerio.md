# Customer.io

`E` is `/v1/environments/{environment_id}`. Name the account and workspace back before writing.

1. GET `E/segments` to reuse one. GET `E/settings/workspace` to check room under the data-driven segment limit.
2. Confirm the events and attributes exist: POST `E/event_names/profile_count` and `E/attributes/profile_count` (these only count).
3. POST `E/segments` with `name`, `description`, `conditions` (`and` or `or`) and `type` `dynamic`. List first before retrying.
4. Poll `E/segments/{id}/status` until `complete`.
5. `E/segments/{id}/count` for everyone who matches; `E/segments/{id}/metrics` for `subscribed_count`.

Traps:
- `within` is in seconds; 0 means ever.
- "Has not done" an event that has never fired matches everyone. Check the event first.
- `concealed` true means the count is hidden, not zero.
- A profile attribute is matched as an `attribute_change` condition, not an `attribute` leaf. Read the vendor's segment conditions skill with `cio_skills_read` before writing one.
- `subscribed_count` is for email. For SMS or a subscription topic, add that rule or ask for the app figure.

Source: https://docs.customer.io/ai/mcp/get-started/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
