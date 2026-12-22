# Attentive

Connect read-only. Check the company with `get_user`.

1. `list_metrics` for definitions and breakdowns.
2. `query_metrics`: each week with explicit dates, totals and by day.
3. `get_campaign_metrics` for SMS, email and push, by campaign; read every page.
4. Journeys: `list_journeys`, then `query_metrics` by journey if offered.

Traps:
- Ask for the attribution windows (new accounts: text delivered 24 hours, text clicked, email opened and clicked 5 days). Changing them rewrites history.
- The app's dashboard dates revenue by conversion; its Campaign Performance Report dates by send. Never mix.
- A week stays provisional until the longest window has closed after its last send.
- SMS click and unsubscribe rates use total, not unique. Conversion rate is over clicks, not recipients.
- Pending is not zero. Print company, dates, time zone and windows.

Source: https://docs.attentive.com/docs/mcp-capabilities , https://help.attentive.com/hc/en-us/articles/17876570005140 , https://help.attentive.com/hc/en-us/articles/7050482152212 , https://help.attentive.com/hc/en-us/articles/37873174009620 , https://help.attentive.com/hc/en-us/articles/360042001331 , https://help.attentive.com/hc/en-us/articles/6023986879380, checked 2026-12-22.
