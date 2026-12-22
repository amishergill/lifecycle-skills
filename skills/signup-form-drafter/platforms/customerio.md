# Customer.io

`E` is `/v1/environments/{environment_id}`. Read the vendor's sign-up form instructions with `cio_skills_read` first, and GET `E/design_studio/sign_up_forms` for the house style.

1. POST `E/design_studio/sign_up_forms` with `name`, `content`, `outputs` (`in_app`, `embedded` or `hosted`).
2. One `x-form` with an `x-input` (`name="email" type="email" required`), `x-email-consent` holding the merchant's wording, and an `x-cta type="submit"`. Keep the generated `form-id` and `form-url`.
3. Preview with POST `E/previews/carta_content`. Stop here: it is a draft.

After a clear yes only:
4. POST `.../sign_up_forms/{id}/publish`, mapping each field to an attribute (consent to `cio_email_consent`). Publishing a live form republishes at once.
5. PUT `.../settings` for targeting, then PUT `E/in_app_broadcasts/{id}` with `update_type` `send` or `schedule`. This needs a JavaScript source connected.

Report: `E/in_app_broadcasts/{id}/output_metrics` gives `viewed` and `converted`. `E/sign_up_forms/metrics` is lifetime, not weekly: say which was used.

Source: https://docs.customer.io/messaging/send/sign-up-forms/create/, https://us.fly.customer.io/v1/agent/skills, checked 2026-12-22.
