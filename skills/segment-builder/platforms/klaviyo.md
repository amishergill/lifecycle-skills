# Klaviyo

Calls:
- `get_segments` (max page size 10), `query_segment_values` (`total_members`), `get_lists` (max page size 10) and `get_metrics`.
- `create_or_update_segment` builds it, for example email consent AND zero Placed Order in the last 90 days. It returns `is_processing: true` while the segment computes.
- `get_segment` with `additional_fields_segment=['profile_count']`, read after processing finished.

Traps:
- In a definition, condition groups are ANDed. Conditions inside a group are ORed (per Klaviyo's docs; the opposite of Omnisend).
- Metrics can share a name (for example, two called Placed Order). Use the ID and say which.
- Wait for `is_processing: false` before reading the size.
