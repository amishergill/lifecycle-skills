# Omnisend

- `rows: []` means nothing was sent: report it as no sends, not as zero results.
- One `post_analytics_reports` request holds up to 4 queries: each week by `marketingActivityID`, and each week by day and `messageChannel`. Report reads are limited per day, so save the result.
- Use `lastWeek` or `custom` dates with the brand's time zone (`get_brands_current`). `last7Days` includes today.
- Metrics: `sent`, `clickedUnique`, `attributedOrders`, `attributedRevenue`, `unsubscribedUnique`, `markedAsSpamUnique`.
- Reports date by send date; Statistics date by event date. Use Reports for both weeks and do not mix them.
- No name dimension: get campaign names from `get_campaigns`, matched on `marketingActivityID`.
