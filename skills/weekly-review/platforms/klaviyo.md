# Klaviyo

Calls:
- `get_account_details` for timezone and currency. It has no attribution window field, so ask for the window.
- `get_metrics` to find the Placed Order metric ID.
- `get_campaign_report` and `get_flow_report` for one week, with offsets in the timeframe and `conversion_metric_id`.
- `query_metric_aggregates`, weekly, with `count` and `sum_value`.

Traps:
- There can be two Placed Order metrics with the same name (for example, one per integration). Check which one has data, or ask.
- Reports are dated by send time, metric aggregates by event time. Do not compare the two.
- Report calls are limited to 1 a second, 2 a minute, 225 a day.
- A weekly aggregate can return an extra leading bucket before the start of the filter. Match buckets by date.
- Ask for only the account fields you need; account details also hold contact information.
