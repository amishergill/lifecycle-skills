# Omnisend

Read: `get_automations`, then `get_automations_id` for each. Schedule is separate (`get_automations_id_schedule`; 204 means none). Numbers: one `post_analytics_reports` query filtered to automations, grouped by `marketingActivityID` and `messageID` (10 a minute, 55 a day). Do not read contact records.

| Look for | In the data |
|---|---|
| Unsubscribe step | `action.type: unsubscribe`. Real and brand wide for every channel listed |
| Who can get messages | `settings.sendingThresholds`: `subscribed` is safe; `nonSubscribed` or `all` reaches people who did not subscribe |
| Purchase ends it | `exitConditions` includes `placed order` |
| Two flows, one person | same `trigger.condition.event` and no `overlapLimiter` |
| Any-channel trigger | `subscribed to marketing` with no `channel_subscribed_to` filter; `first_subscription` skips existing subscribers |
| Re-entry | `frequencyLimiter` |
| Click split too early | `split` with a `message` filter and no `delay` after that send |
| Leaves instead of skipping | `isSkipAllowed: false` (push defaults to false) |
| Still shopping | `trigger.inactivitySettings`, not a delay block |

Changing: enabled flows cannot be edited (409); disabling needs `keep` or `exit` for people inside. Replacing blocks deletes any you leave out.
