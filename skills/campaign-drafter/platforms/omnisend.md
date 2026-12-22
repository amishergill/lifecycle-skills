# Omnisend

1. `get_segments` for audience IDs. Import or pick an email template; keep the ID returned on import, it did not show in the template list.
2. `post_campaigns` with `channel`, `type` (`regular`, `abTest`, `booster`) and `name`.
3. A/B: `abTest.settings.testSizePercent` 10 to 100 (100 means no winner send), plus `winningMetric` (`openRate` or `clickRate` only) and `decisionTime` unless 100. Variants `a` and `b` each take a subject and `templateID`. No top-level `content`.
4. Always set both the audience (`includedSegmentIDs`; empty means all subscribers) and `sendingSettings.strategy`. The defaults can mean an immediate send to everyone.
5. SMS needs stop and unsubscribe texts.
6. Check the sender address on the draft. The default was an Omnisend domain.

Sending: an A/B test needs at least 10 contacts. A smaller audience can be saved, but the send fails with `409 audience-too-small`. New segments can take a couple of minutes to show a count.

Send only after a clear yes. Do not retry a send that errored or timed out; read the campaign status first.

Results: `post_analytics_statistics`, filtered by `marketingActivityID` with the `messageTitle` dimension, gives sent, opens and clicks per version (the subject is the title). It groups by event date; the in-app reports group by send date. Treat very early opens with care, they can be automatic.

The default Omnisend sender domain can land in spam. Set up your own sending domain before a real send.
