# Braze

Ask which workspace (`get_workspaces`). Drafting needs a dashboard user with write permission; a 403 means it is missing.

1. `get_default_brand_guideline` (if none is set, `get_brand_guidelines`), `get_email_templates`, `get_workspace_tags`.
2. Email: `create_email_template` with `template_name`, `subject`, `body`; optional `preheader`, `plaintext_body`, `tags` (must already exist).
3. `create_campaign` (draft: targeting, schedule, delivery controls, conversion events, entry limits), then `create_campaign_message_variation`, or `create_campaign_message` for a mixed-channel draft.
4. A/B: `update_campaign_distribution` for the split and control share.
5. `get_campaign_draft` and report what differs. A person launches in the dashboard.

Traps:
- Set a conversion event before launch. It cannot be added to past sends.
- Drag-and-drop email templates cannot be read or created here. Build those by hand.
- `edit_campaign` also changes live campaigns: check `enabled` and `draft` first, and get a clear yes for a live one. `stop_campaign` can only be undone by relaunching in the dashboard.
- If a create errors or times out, check the list by name before retrying, or you may make a duplicate.
- Edits made this way are not in campaign edit history, so list every change you made in your report.
- Reach: segment size is not the number reachable. Ask for the dashboard's reachable count for the channel.

Source: https://www.braze.com/docs/user_guide/brazeai/mcp_server/available_api_functions , https://www.braze.com/docs/user_guide/brazeai/mcp_server/operator_connect, checked 2026-12-22.
