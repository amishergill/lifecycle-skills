# Attentive

Signup forms are sign-up units (creatives). The MCP server reads them and cannot create or edit them.

1. `list_creatives` for live units, then `get_creative` for type, template settings and display rules.
2. Write the draft: copy, fields, targeting, consent wording, test plan.
3. The person builds it in the app: save as draft, preview and test. Activating or scheduling needs their own yes.

Traps:
- Check display rules so the new unit does not stack on a live one.
- Results come from the app report (default 30 days): impressions, clicks, CTR, email and text subscribes. Use subscribes, not clicks: "Clicks" counts only the text subscribe button.
- Activating an A/B test activates all its units.
- Unit test significance is worked out on text subscribers only.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://help.attentive.com/hc/en-us/articles/54299812668308 , https://help.attentive.com/hc/en-us/articles/15798018668564 , https://help.attentive.com/hc/en-us/articles/39443983013908, checked 2026-12-22.
