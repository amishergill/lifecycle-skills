# Customer.io

Start with `cio_prime` and `cio_auth_status`. Read with `cio_read_api`; below, `E` is `/v1/environments/{environment_id}`. Find which of three test types this is.

1. Automation experiment: `E/experiments`, then `E/experiments/{id}`. Per variant take `exposed` as people and `resolved_converted` as conversions.
2. Action split (A/B step): `E/actions/{action_id}/split_metrics`. Take `sent`, `human_clicked`, `converted`.
3. One-time send (API name: newsletter): `E/newsletters/{id}/template_metrics`, where the control has `test_group_id` 0.

Traps:
- An experiment's `rate` is `resolved_converted / resolved`, so people still pending are left out. Say how many are pending and whether the enrollment and observation windows have ended.
- Holdout rows in a split show as sent and delivered though nothing went out. Holdout conversions count from send, so do not compare them with treatment conversions counted from open or click.
- A test group's `winner` is a flag, not a significance test. Run the check in SKILL.md.
- If the counts are not unique people, ask for unique clicks or orders from the app.

Applying a winner, ending a test or any experiment transition changes live sending: get a clear yes first. Ending a one-time send test without `scheduled_at` sends the remainder immediately.

Source: https://docs.customer.io/ai/mcp/get-started/, https://docs.customer.io/messaging/send/workflows/a-b-test-automations/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
