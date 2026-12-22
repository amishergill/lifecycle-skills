# Customer.io

A one-time send is called a newsletter in the API. Name the account and workspace back before any write, and dry run each write. `E` is `/v1/environments/{environment_id}`.

1. `cio_write_api` POST `E/newsletters` with `name` and `send_percentage` 100. List first before retrying a create.
2. PUT `E/newsletters/{id}`, one `update_type` per call: `main`, `channel`, `recipients`, `tracking`. Leave `schedule` until approved.
3. GET `E/newsletters/{id}/templates`, then PUT `E/templates/{template_id}` with `subject`, `preheader_text`, `body`.
4. Read back and check `from_identity_id`, `deduped`, `send_to_unsubscribed` (false), the subscription topic, `tracked`, Liquid and preheader.

Traps:
- Every `recipients` write needs `subscription_topic_id` again. Leaving it out clears it and can widen the audience to people who opted out.
- `recipients` has no `segment_ids` field. The audience goes in `filters` (base64 plus URL encoded JSON), which beats `send_to_everyone`.
- A field under the wrong `update_type` can be ignored without an error, so re-read after every write.
- `send` fires immediately. Never call it after `schedule`.

Sending or scheduling needs `write:live` and a clear yes. A/B: set up the test groups in the app; a winner must be chosen within 7 days.

Source: https://docs.customer.io/ai/mcp/get-started/, https://docs.customer.io/messaging/send/broadcasts/one-time-sends/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
