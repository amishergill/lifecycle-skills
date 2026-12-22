# Resend

Resend has no form builder. Draft the form as HTML for the merchant's own site.

1. `list-segments`, `list-topics`, `list-contact-properties` for the IDs.
2. The form posts to the merchant's server, never straight to Resend: the API key stays on the server.
3. The server first looks up the email (`get-contact`, or the same API read). If it exists, do not overwrite `unsubscribed` or topic choices.
4. New address: `POST /contacts` with `email`, `segments`, `topics` (`opt_in`) and any properties.
5. Then `POST /events/send` with an `Idempotency-Key` to start the welcome flow.

Also build by hand: spam protection, double opt-in if wanted, and the view and submit counts, since the signup rate needs both. Confirm arrivals with the `contact.created` webhook.

Show the consent wording as supplied. Adding the form to the live site, and enabling the welcome automation, each need a clear yes. Do not send a test event at an enabled automation without one.

Source: https://resend.com/docs/api-reference/contacts/create-contact, https://resend.com/docs/api-reference/events/send-event, https://resend.com/docs/webhooks/event-types, checked 2026-12-22.
