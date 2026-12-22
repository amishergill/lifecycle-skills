# Attentive

Writes need `?readOnly=false` on the server address (or Read + Write in the Claude connector). Check the company with `get_user` first.

1. `list_campaigns` (duplicates), `list_segments`, `list_email_templates`, `get_brand_voice_settings`, `get_email_branding_styles`.
2. `create_campaign` or `copy_campaign`, then `create_campaign_message_group` (draft, audience, content or send-time A/B), `create_campaign_message` per variant, then `update_sms_message`, `update_email_message` or `update_push_message`.
3. Read back with `get_campaign` and `get_message`.
4. Ask the person to send a test from the app; no test-send tool exists.
5. Show audience, content and time. Only after a clear yes: `schedule_campaign_send`.

Traps:
- `schedule_campaign_send` also resumes any paused message groups in the campaign. Name them in the question. `resume_campaign_send` sends too.
- Smart Sending drops people messaged recently (8 hours by default), so reach can be lower than the segment.
- Local-time sends can send at once to time zones already past, and a send can land in quiet hours.
- Subject-line and send-time tests need a link tracking parameter with `{{message.messageName}}`.
- After a failed write, read state before retrying.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://docs.attentive.com/docs/mcp-installation , https://docs.attentive.com/docs/mcp-limitations , https://help.attentive.com/hc/en-us/articles/18594588582932 , https://help.attentive.com/hc/en-us/articles/12415711039892, checked 2026-12-22.
