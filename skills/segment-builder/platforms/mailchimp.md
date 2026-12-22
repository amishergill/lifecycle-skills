# Mailchimp

Creating needs Write. Each write returns a preview with the conditions and estimated count: show it and wait for a yes.

1. `mailchimp_list_all_segments` to find an existing one; `mailchimp_get_lists_id_segments_id` to copy condition shapes.
2. Classic: `mailchimp_post_lists_id_segments` with `name` and `options{match: any|all, conditions[{condition_type, field, op, value}]}`. Read `member_count`.
3. Advanced (nested groups): find the create tool with `mailchimp_search_tools`, run it with `mailchimp_call_tool`. Definition `schema_version: 2`, `match`, `conditions`, `contacts`.

Traps:
- Advanced: leaving out `contacts` includes everyone, unsubscribed too. Always require email marketing sendable = true.
- Free and Essentials segments: up to 10 conditions, one and/or. A 403 on advanced means the plan lacks it.
- A static segment is a tag. Patching it with an email list replaces all members: do not.
- `no_open` and `no_click` also match people with no activity at all. Opens can be machine opens.
- Dates use the account time zone. An empty count may still be computing.
- For the opted-in count, ask for the app figure if the response does not give it. Report totals only, not the rows from `mailchimp_get_segment_contacts`.

Source: https://mailchimp.com/developer/marketing/api/list-segments , https://mailchimp.com/developer/marketing/concepts/audiences/segments , https://mailchimp.com/developer/mcp/available-tools/core-catalog , https://mailchimp.com/help/about-advanced-segmentation/, checked 2026-12-22.
