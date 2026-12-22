# Iterable

Check which server is connected: only the hosted one builds journeys.

Before drafting: look for journeys on the same event (hosted: ask; self-hosted: `get_journeys`, `triggerEventNames`).

Hosted, after a yes, with write access:
1. Describe the trigger, filters, entry limits, exit, each wait, split and message in full.
2. Ask it to build and stage the journey, leave it off, and not publish, test or trigger it.
3. Ask it to read the definition back, and compare with the draft. Check the canvas for exit and entry limits.
4. The person reviews and publishes.

Self-hosted: give the same steps to build by hand. If asked, after a yes, create the emails with `upsert_email_template` using a new unique `clientTemplateId` and `name`, then `preview_email_template`.

Traps:
- A journey test really sends and updates profiles, even when the journey is off.
- `trigger_journey` messages a real user.
- Test sends, switching on and enrolling existing contacts each need their own yes.

Source: https://support.iterable.com/hc/en-us/articles/54908816228244 , https://support.iterable.com/hc/en-us/articles/4411905637396 , https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://api.iterable.com/api-docs, checked 2026-12-22.
