# Iterable (flows are journeys)

Hosted: ask for each journey's canvas and definition: trigger, filters, waits, splits, messages, entry limits and whether it is on.

Self-hosted: `get_journeys` (50 per page), and again with `state` Archived for a full list. It returns `enabled`, `journeyType`, `triggerEventNames`, `lifetimeLimit`, `simultaneousLimit`. It does not return steps, so ask for a screenshot of each journey.

Numbers: `get_campaigns`, keep those with a `workflowId`, then `get_campaign_metrics` with both dates (10 a minute). Check the campaign names against the journey before attributing numbers to it.

Look for:
- Two live journeys with the same name in `triggerEventNames`.
- Re-entry: read `lifetimeLimit` and `simultaneousLimit`.
- Exit on purchase, and each send's message type: check on the canvas.

Traps:
- A journey test really sends and updates profiles, even when the journey is off. Do not start one without a clear yes.
- `trigger_journey` messages a real user. Not part of an audit.
- "Open Rate" includes clicks. Use unique clicks and purchases.

Change nothing without a clear yes.

Source: https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://api.iterable.com/api-docs , https://support.iterable.com/hc/en-us/articles/54908816228244 , https://support.iterable.com/hc/en-us/articles/4411905637396 , https://support.iterable.com/hc/en-us/articles/213805923, checked 2026-12-22.
