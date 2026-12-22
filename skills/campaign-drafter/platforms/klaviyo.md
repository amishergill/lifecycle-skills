# Klaviyo

Calls:
- `get_segments` or `get_lists` to find the audience.
- `create_campaign_variation` to add versions for an A/B test.
- `send_campaign` only after a clear yes.
- `create_campaign` (`tool_version` "2026-10-15") with one audience, one message and one variation.
- `get_campaign_messages` (filter by campaign ID, include `campaign-variations`) to get the variation ID, then `assign_template_to_campaign_variation`.
- `get_campaign` with audiences and messages included.

Traps:
- Attaching a template makes a copy with a new ID.
- Klaviyo fills in a send strategy (recipient time zone) and a send time equal to the creation time. The status stays draft, nothing is scheduled. Do not report that time as a chosen send time.
