# Attentive

Check the company with `get_user`. Writes need `?readOnly=false`.

1. `list_segments` to find an existing one; `get_segment` to copy its definition shape.
2. `create_segment` with a search definition, using the tool's own schema for field names.
3. `get_segment` to read the rules back, then `get_segment_counts` for counts by channel and fatigue.
4. Change only with `update_segment`, after a yes.

Traps:
- Dynamic segments use All or Any groups. Counts exclude opt-outs.
- Report each channel's count and fatigue, not one headline number. A missing count is not zero.
- The REST `POST /v2/segments` makes an empty manual segment with no rules. Do not use it for a rule segment.
- After a failed create, run `list_segments` before retrying.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://help.attentive.com/hc/en-us/articles/360051937411 , https://docs.attentive.com/reference/createsegment, checked 2026-12-22.
