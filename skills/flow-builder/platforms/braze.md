# Braze (no tool builds a Canvas)

Before drafting: `get_canvas_list` and `get_canvas_details` for flows on the same event, and `get_events_list` and `get_custom_attributes` for real names.

Give a build sheet to enter in the Canvas editor:
- Entry: schedule type, trigger event, audience with subscription state for each channel.
- Entry limits and re-entry.
- Exit rules: the goal event (for carts, the purchase event).
- Each step in order: delay, split condition, message with subject or text.
- Conversion events and window, variants or control group.

If asked, after a yes, `create_email_template` for each email (`template_name`, `subject`, `body`) so the person can pick it in the step. Check names first so a retry does not duplicate.

Do not use the Operator tools to build it: Operator Connect acts without approval at each step.

The person saves it as a draft, sends tests and launches. Then read it with `get_canvas_details` and report differences. For settings the response does not show, ask for a screenshot.

Source: https://www.braze.com/docs/user_guide/brazeai/mcp_server/available_api_functions , https://www.braze.com/docs/user_guide/brazeai/mcp_server/operator_connect , https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details, checked 2026-12-22.
