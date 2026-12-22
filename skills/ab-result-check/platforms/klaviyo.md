# Klaviyo

Calls:
- `get_campaigns` (include `campaign-messages`): shows drafts with `ab_test`, variation count, winner metric, winner percentage and wait hours. `tool_version` is required.
- `get_campaign_report` with `group_by` `variation`, `variation_name`, `campaign_message_name`: results per version.

Traps:
- Campaign lists are large. Use filters and ask for only the fields you need.
- A sent campaign may have no row in a report. Do not assume every one does.

Method:
- Read the test period results for each variation, not the continuous results or the winner send.
- If the rows do not give that, ask the person to paste the numbers.
- Klaviyo's significance label uses a win probability, so it can differ from this check. Say which rule you used.
- A test that ended on a date can promote the highest rate without it being significant.
