# Resend

Before creating: `get-automation` for flows on the same event.

1. `manage-events` (`list`, then `create` if needed). Field types are string, number, boolean or date.
2. `create-template` then `publish-template`.
3. `create-automation` with `name` and `workflow.steps`, each step linked by `next` or `branches`. Leave `status` out: it is created disabled.
4. `get-automation` and compare with the draft.

| Need | Setting |
|---|---|
| Purchase ends it | `wait_for_event` on the purchase event the store sends: `event_received` ends, `timeout` goes to the next message |
| Re-entry | `skip_repeats` (`always`, or `for` 1 hour to 90 days). If saving fails on it, the team does not have it: say so |
| Delay | up to 30 days per step |
| Unsubscribe link | put `{{{RESEND_UNSUBSCRIBE_URL}}}` in every template |
| First name | a template variable with a fallback, mapped to `contact.first_name` on the send step |

Limits: one trigger, email sends only, no percentage split step, and branches cannot rejoin. Build SMS and holdouts outside this flow.

Enabling (`update-automation`) starts sending and needs a clear yes. So does `send-event`: it starts every enabled automation on that event and creates the contact if the email is new. For a test, use `send-email` to your own address, only when asked.

Source: https://resend.com/docs/dashboard/automations/introduction, https://resend.com/docs/dashboard/automations/steps, https://resend.com/docs/mcp-server, checked 2026-12-22.
