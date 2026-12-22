# Mailchimp

Mailchimp's API edits one thing: the audience's default hosted form. Popups and field layout are built by hand in the app.

1. `mailchimp_get_lists_id` for `double_optin`.
2. Find the merge field and signup form reads with `mailchimp_search_tools`; run them with `mailchimp_call_tool`. Fields follow the merge fields and their `public` setting.
3. Give the draft as text: `signup_message`, `unsub_message`, `signup_thank_you_title`, fields and consent wording.

Traps:
- Writing to the signup form changes the live page at once. There is no draft. Show before and after, and write only after a clear yes.
- For a popup, hand over copy, fields, timing and targeting, and have the person save it unpublished.
- With double opt-in, signups stay `pending` until confirmed. Count confirmed separately.
- For views and signups per form, ask for figures from the app or site analytics.

Source: https://mailchimp.com/developer/marketing/api/list-signup-forms/customize-signup-form/ , https://mailchimp.com/developer/marketing/api/lists , https://mailchimp.com/developer/mcp/available-tools/full-catalog, checked 2026-12-22.
