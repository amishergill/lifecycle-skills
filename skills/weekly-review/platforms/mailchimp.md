# Mailchimp

Read only is enough.

1. `mailchimp_get_search_campaigns` or `mailchimp_get_campaigns` for both weeks.
2. `mailchimp_get_reports_id` per campaign: `emails_sent`, `bounces`, `clicks.unique_subscriber_clicks`, `ecommerce.total_orders` and `total_revenue`, `unsubscribed`, `abuse_reports`.
3. `mailchimp_get_lists_id_activity` for daily subscribes and unsubscribes (set `count`).
4. Flow figures: ask the person for them from the app.

Traps:
- Use `unique_subscriber_clicks` (people), not `unique_clicks` (links).
- Rates are over delivered. Add up counts before working out a rate.
- `total_revenue` leaves out tax and shipping; `total_spent` does not. Never mix them.
- Default attribution is last touch, 5 days after an open and 30 after a click. Ask what this account uses, print it, and print the pull date: last week is still collecting.
- Group revenue by `currency_code`.
- At most 10 connections at once. Fetch reports a few at a time. A failed read is failed, not zero.

Source: https://mailchimp.com/developer/marketing/api/reports , https://mailchimp.com/help/about-email-campaign-reports/ , https://mailchimp.com/help/about-mailchimp-attribution/ , https://mailchimp.com/developer/marketing/api-concepts/rate-limits-and-timeouts, checked 2026-12-22.
