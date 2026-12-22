# Klaviyo

Calls:
- `get_flows`, then `get_flow` with `additional_fields_flow: ["definition"]`: trigger, profile filter, splits, delays, emails (subject, preview, Smart Sending per message, status).
- `get_lists` to turn a trigger's list ID into a name and opt-in type.
- `get_flow_report`: flow numbers.

Traps:
- Each message has its own status, separate from the flow's status. Check both.
- Smart Sending is set per message, so read every one.
- A conditional split can be a random percentage split, not a real condition.
- Definitions may not include a re-entry setting. Ask the person or check the screen; do not assume.
- Flows with the same trigger type can use different lists, so compare list IDs, not the trigger type alone.


Also check: cart, checkout and browse flows excluding each other, and "Placed Order zero times since starting this flow" or equivalent. Change nothing without a clear yes.
