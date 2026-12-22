# Resend

Segments are fixed lists with a name and no filter rules. Work out the members yourself, then add them.

1. `list-segments` to find an existing one.
2. Gather data: `list-contacts` (page until `has_more` is false); `get-contact` for custom properties; `list-broadcast-recipients` for who was delivered to or clicked; orders from the store.
3. Apply the rules and report the count before writing.
4. `create-segment` with `name`, then `add-contact-to-segment` per member, within 10 requests a second. For large lists use `create-contact-import` with `content` (CSV text) and `segmentIds`.
5. Verify with `list-contacts` by `segmentId`: count everyone, then those not unsubscribed.

Traps:
- Membership does not refresh. Put the date built in the name and rebuild before each use, or add people going forward with an `add_to_segment` automation step.
- Never include an `unsubscribed` column in an import: it upserts by default and could resubscribe people.
- Page cursors on recipient lists are row IDs, not contact IDs.
- Never list the individual contacts in the report.

Email only: get SMS counts from the system that holds phone consent.

Source: https://resend.com/docs/api-reference/segments/create-segment, https://resend.com/docs/api-reference/contacts/list-contacts, https://resend.com/docs/api-reference/contacts/create-contact-import, checked 2026-12-22.
