# Attentive

Connect read-only. Check the company with `get_user` first.

1. `list_campaigns`, `get_campaign`, `get_campaign_message_group` for the variants and schedule.
2. `list_metrics`, then `get_campaign_metrics` with a variant breakdown and explicit dates (the default is the last 30 days).
3. Need per variant: delivered, clicks, conversions, unsubscribes. If any is missing, ask for the variant table from the app.
4. Journey experiments: ask for the results shown on the message step inside each variant. Sign-up unit tests: ask for the app report.

Traps:
- A "Winner" label in a pick-a-winner test is not significance. "Statistically Significant" shows only on 100% split tests. Run `scripts/ab_check.py` and label the verdict yours.
- Use test sample figures only, not the winner send (default sample 20% for 2 hours).
- Click and unsubscribe rates for SMS count total, not unique. Ask for unique people who clicked before testing.
- Pending is not zero. Metrics can take up to 24 hours, revenue longer.
- A journey test ended on a fixed duration picks a winner regardless.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://help.attentive.com/hc/en-us/articles/12415711039892 , https://help.attentive.com/hc/en-us/articles/360051938171 , https://help.attentive.com/hc/en-us/articles/39443983013908, checked 2026-12-22.
