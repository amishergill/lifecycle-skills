# Braze

1. `get_workspaces`, then `get_workspace_segments` to find an existing one (it leaves out archived and suppression lists).
2. `get_segment_filters` for the filters, `get_events_list` and `get_custom_attributes` for real names.
3. `create_segment`, then `get_segment_details` for `estimated_size` and `estimated_size_updated_at`. Later history: `get_segment_data_series`.
4. Emailable or textable count: the rules plus the subscription filter for that channel. Ask before creating this second segment, or ask for the reachable figure shown in the dashboard.

Traps:
- The size is an estimate, filled in later and refreshed about daily. A missing value, or one dated before your change, means not ready, never zero. For an exact count, ask them to run it in the dashboard.
- Event property filters look back 30 days at most. Longer needs a Segment Extension (up to 730 days), built in the dashboard.
- `edit_segment` replaces the whole filter tree, so only with a clear yes, sending every filter you keep.
- `archive_segment` can also archive dependent segments, campaigns and Canvases. This skill does not archive.
- If `create_segment` errors, check the list by name before retrying.

Source: https://www.braze.com/docs/api/endpoints/export/segments , https://www.braze.com/docs/user_guide/audience/segments , https://www.braze.com/docs/user_guide/brazeai/mcp_server/available_api_functions, checked 2026-12-22.
