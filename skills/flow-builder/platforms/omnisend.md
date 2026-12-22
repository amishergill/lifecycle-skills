# Omnisend

Before creating: `omnisend_reference` topics `automations` and `automation_content`; `post_event_metadata_query` for the trigger event and origin; `get_automations` for flows on the same event. Create with `post_automations` (created disabled).

| Need | Setting |
|---|---|
| Purchase ends it | `exitConditions` with `placed order` |
| Only subscribers | `settings.sendingThresholds` = `subscribed` |
| One flow per person | `overlapLimiter` |
| Re-entry | `frequencyLimiter` |
| Still shopping | `trigger.inactivitySettings` |
| Skip, don't drop | `isSkipAllowed: true` on each send |
| Click split | filter `type: message`, `field: blockID`, `operator: clickedEmail`, `value`: that send's temporaryID |
| Test paths | `abTesting` block; new entrants only, no automatic winner |

A flow cannot end on a delay. Abandonment emails need an abandoned products section. Imported templates do not show in the template list, so keep the returned ID. Check the sender address before enabling.

Editing: an enabled flow cannot be edited (409), and disabling needs `keep` or `exit` for people inside. Replacing blocks deletes any you leave out. PATCH cannot edit inside split branches.

What creates require (they are rejected without it):

| Create | Needs |
|---|---|
| Email template | `columns[0].width` on every section; `styleProperties` on blocks |
| Template general settings | button presets: `borderRadius`, `fontFamily`, `fontSize`; text presets: `fontFamily`, `lineHeight` |
| Product recommender | `type` is one of `newest`, `popular`, `personalized`, `recentlyViewed`, `mostViewed` |
| `inactivitySettings` | `duration` |
| `sendSms` | `compliance.stopKeywordText` and `compliance.unsubscribeLinkText` |

After creating: Omnisend makes its own copy of each email per flow step, so edits go in the flow, not the saved template. The default sender is a soundest1.com address. A 7 day frequency limit reads back as 1 week. Back in stock only reaches people who signed up for that alert.

Testing a flow: the MCP cannot fire a custom event, so give the test flow a built-in trigger and limit it to a test tag. After the test contacts enter, confirm the send in `post_analytics_statistics` (needs a `timestamp` dimension) before calling the flow live; an enabled flow alone is not proof it sends.
