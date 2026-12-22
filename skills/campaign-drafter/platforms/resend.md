# Resend

1. `list-domains` (verified sender), `list-segments`, `list-topics`.
2. `create-broadcast` with `name`, `segmentId`, `from`, `subject`, `text`, plus `html` and `previewText`. It saves a draft; leave any send or schedule field unset.
3. Choose the topic in the dashboard.
4. `get-broadcast` and report what was saved.

Traps:
- A segment is required. Without a topic, the send goes to every subscribed contact in the segment and ignores topic opt-outs.
- Include `{{{RESEND_UNSUBSCRIBE_URL}}}`. Personalize as `{{{FIRST_NAME|there}}}`.
- Scheduling counts as sending: `send-broadcast` with `scheduledAt` needs the same yes.
- `compose-broadcast` content cannot be sent until the broadcast is opened in the dashboard editor.
- If a create times out, `list-broadcasts` before trying again, or you get two drafts.
- Before `compose-broadcast` on an existing draft, read `get-tiptap-json-content`, or its content is overwritten.
- Segments show no size. Count with `list-contacts` by `segmentId`, paging until `has_more` is false, and leave out unsubscribed contacts.

A/B test: split the audience at random into two segments and make one broadcast for each. Test emails are sent from the button in the dashboard.

`send-broadcast` only after a clear yes. Canceling does not recall mail already sent.

Source: https://resend.com/docs/api-reference/broadcasts/create-broadcast, https://resend.com/docs/api-reference/broadcasts/send-broadcast, https://resend.com/docs/dashboard/broadcasts/editor, checked 2026-12-22.
