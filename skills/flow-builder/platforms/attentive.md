# Attentive

Flows are journeys. Writes need `?readOnly=false`. Show the plan and get a yes before writing.

1. `list_journeys` (same trigger), `list_journey_templates`, `list_journey_triggers`, `list_user_attributes`.
2. `create_journey` (new, a draft) or `create_journey_draft` (from a published one). A new draft changes node and message IDs: re-read with `get_journey_graph`.
3. `get_journey_configuration` for allowed steps, then `add_journey_node`, `update_journey_node`, `update_journey_branch`, `update_journey_message`.
4. `update_journey_exit_rules` and `update_revision_settings` (re-entry).
5. Read back. Going live is `publish_journey`, only after its own yes: it starts enrolling and sending.

Traps:
- `update_journey_exit_rules` replaces all draft rules: read them first. Up to 10 rules.
- `add_journey_node` is not retry safe: re-read the graph before repeating.
- For a welcome flow test, Smart Sending and Quiet Hours must be off; put them back before publishing.
- `pause_journey` lets people inside finish by default. Never delete.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://docs.attentive.com/docs/mcp-limitations , https://help.attentive.com/hc/en-us/articles/46432895619860 , https://help.attentive.com/hc/en-us/articles/360051938171, checked 2026-12-22.
