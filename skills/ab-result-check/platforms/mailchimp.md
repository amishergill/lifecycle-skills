# Mailchimp

Connect `https://mcp.mailchimp.com/mcp` with Read only.

1. `mailchimp_get_search_campaigns` or `mailchimp_get_campaigns` to find the test.
2. `mailchimp_get_campaigns_id`: `variate_settings` gives `winner_criteria`, `test_size`, `wait_time`, the winner and `combinations[]` with `recipients`.
3. Ask for each combination's clicks, orders, unsubscribes and bounces from the app report. Use these for the check.
4. `mailchimp_get_reports_id`: `ab_split.a` and `.b` (`recipient_clicks`, `unsubs`, `bounces`, `abuse_reports`) to cross-check. Orders and revenue there cover the whole campaign, so never split them between versions.

Traps:
- An empty or missing `ab_split` is not zero. Multivariate tests are not in it.
- Parent totals cover the whole campaign. Compare combinations only, never the winner send.
- Run the check on recipients minus bounces, and say so.
- `winner_criteria` of `opens` shows what Mailchimp picked, not what sold more. Apple Mail Privacy Protection inflates opens.
- No significance figure comes back. Run `scripts/ab_check.py` yourself.
- A tie sends the first combination; no opens or clicks at all sends the last. Neither is a winner.

Source: https://mailchimp.com/developer/marketing/api/reports/get-campaign-report/ , https://mailchimp.com/help/create-ab-tests/ , https://mailchimp.com/help/about-ab-tests/ , https://mailchimp.com/help/about-multivariate-tests/ , https://mailchimp.com/help/apple-privacy-faq/, checked 2026-12-22.
