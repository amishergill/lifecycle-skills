# Mailchimp

The MCP server has no automation tools. Audit from the app.

Ask the person for each flow: on or off, trigger and filters, exit, re-entry, every step in order (waits, splits, subject lines) and sends, clicks, orders and unsubscribes for a stated period. Screenshots of the flow builder work.

With Marketing API access, classic automations can also be read:
1. `GET /automations`: `status` (`save`, `paused`, `sending`), `emails_sent`, `trigger_settings.workflow_type`.
2. `GET /automations/{id}/emails`: `position`, `delay`, `status`, `settings.subject_line`, `report_summary`.

Traps:
- An empty `/automations` list does not mean there are no flows. Newer automation flows are only in the app.
- List activity (`mailchimp_get_lists_id_activity`) leaves out automation sends, so never use it for flow volume.
- Do not start or pause anything through the API. Starting sends real mail: the person does it.

Source: https://mailchimp.com/developer/mcp/available-tools/full-catalog , https://mailchimp.com/developer/marketing/api/automation/list-automations/ , https://mailchimp.com/developer/marketing/api/customer-journeys/ , https://mailchimp.com/help/about-classic-automations/, checked 2026-12-22.
