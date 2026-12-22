# Iterable (give the rules to build by hand)

No tool creates a rule-based segment, and `create_list` makes a plain list that does not update itself.

1. Self-hosted: `get_lists` for an existing dynamic or static list, and `get_user_fields` for field names. Hosted: ask what lists exist.
2. Write the rules in Iterable's segmentation terms (profile fields, events, time window, subscription to the message type) for the person to build and save as a dynamic list.
3. After it is built, `get_list_size` (5 a minute). It returns a string and can fail with 503: report that as not read, never zero.
4. Opted-in count: ask them to add the subscription rule and give you the figure from the app.

Limits in the app: some comparators take 100 values at most, and regex 1,000 characters.

Do not use `subscribe_to_list` to fill a segment: it changes real profiles. Do not list members or start export jobs just to count.

Source: https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://api.iterable.com/api-docs , https://support.iterable.com/hc/en-us/articles/29471638325524, checked 2026-12-22.
