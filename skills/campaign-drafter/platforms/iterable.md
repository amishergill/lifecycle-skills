# Iterable

Hosted: ask for a template or draft only, with write access, and say not to schedule or send.

Self-hosted (writes on):
1. `get_message_types`, `get_channels` for the message type and channel rules.
2. `upsert_email_template` with a new unique `clientTemplateId` and `name`, plus `subject`, `preheaderText`, `fromName`, `fromEmail`, `html`, `messageTypeId`. It updates every matching template, so never reuse either value. For SMS, use the SMS template upsert.
3. `get_template_by_client_id`, then `preview_email_template`.
4. Campaign, only if asked: `create_blast_campaign` with `templateId`, `name`, `listIds`, `suppressionListIds`. Global suppression lists are not added for you, so ask which to pass.
5. `get_campaign` right after. If it shows as scheduled rather than draft, say so at once and ask before cancelling. A direct API call must send `scheduleSend: false`, because the default is true.

Needs a clear yes each time: `send_email_template_proof`, `schedule_campaign` (up to 21 days ahead, UTC), `send_campaign` (sends now). `create_triggered_campaign` makes a campaign that is already Ready, so ask first.

After a timeout on a create or send, look it up before repeating. For an A/B test, give the person the setup to enter, and start it only on a clear yes. A subset test cannot use recipient time zone sending.

Source: https://api.iterable.com/api-docs , https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://github.com/Iterable/mcp-server/blob/main/src/tools/campaigns.ts , https://support.iterable.com/hc/en-us/articles/54908816228244, checked 2026-12-22.
