# Mailchimp

The MCP server cannot create, edit or read flows. Deliver a written spec and have the person build it in the app.

1. Before drafting, ask which flows already start on the same event.
2. Optional reads for the spec: `mailchimp_get_lists`, `mailchimp_list_all_segments`, `mailchimp_get_templates`.
3. Hand over: trigger and filters, exit condition, re-entry, then each delay, split and email with subject, preview text and purpose.
4. Tell them to keep it off until they have sent tests and checked the exit. Switching on needs their own yes.

Trap: the one journey API call, `POST /customer-journeys/journeys/{journey_id}/steps/{step_id}/actions/trigger`, pushes a real contact into a step built in the app. It builds nothing and can send mail: do not call it without a yes naming the contact.

Source: https://mailchimp.com/developer/mcp/available-tools/full-catalog , https://mailchimp.com/developer/marketing/api/customer-journeys-journeys-steps-actions/ , https://mailchimp.com/developer/api/marketing/automation/, checked 2026-12-22.
