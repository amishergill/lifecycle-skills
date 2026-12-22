# Attentive

Flows are journeys. Connect read-only; check the company with `get_user`.

1. `list_journeys`, then `get_journey`.
2. `get_journey_graph`: it returns the draft by default, so ask for the live version. Read a draft too if one exists.
3. `get_journey_branch`, `get_journey_message` (also Smart Sending and Quiet Hours), `get_journey_exit_rules`, `get_revision_settings` (entry frequency; choose live or draft).
4. Numbers: `list_metrics`, then `query_metrics` by journey if offered, else ask for the app's journey report.

Traps:
- Exit rules are not applied to legal and welcome messages in the welcome journey.
- AI Journey messages ignore brand quiet hours.
- Journey CTR counts non-unique clicks and can look high.
- The journey report leaves out legal messages; dashboard journey totals include them.
- Change nothing without a clear yes.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://help.attentive.com/hc/en-us/articles/46432895619860 , https://help.attentive.com/hc/en-us/articles/360052557251 , https://help.attentive.com/hc/en-us/articles/15799070189332 , https://help.attentive.com/hc/en-us/articles/360051987231, checked 2026-12-22.
