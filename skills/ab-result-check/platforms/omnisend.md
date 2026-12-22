# Omnisend

- `get_campaigns_id` (or `get_campaigns` with `include: abTest`) reads the test settings.
- `post_analytics_statistics`, filtered by `marketingActivityID` with the `messageTitle` dimension, gives sent, opens and clicks per version (the subject is the title). It groups by event date, so if a winner send went out, use the numbers from the app for the test period only.
- Omnisend's automatic winner uses open rate or click rate only. Treat its pick as a setting, not proof: check it here.
- Never call the winner, stop or resume operations without a clear yes.
