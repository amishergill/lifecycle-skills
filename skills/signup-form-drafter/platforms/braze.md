# Braze (build by hand, no tool creates forms)

Write the copy, fields, targeting and settings for the drag-and-drop editor. Two options:
- In-app message with the email sign-up template. It sets the global email state to Subscribed by default; ask which state and subscription group the brand wants.
- Landing page with an Email Capture block (one per page), optional required checkbox, confirmation page. Publishing needs the "Publish Landing Pages" permission.

Before drafting: `get_campaign_list` and `get_campaign_details` for live in-app messages that could stack, and `get_default_brand_guideline` for voice.

Traps:
- Link to a landing page with the `landing_page_url` Liquid tag so known users are updated. A visit through the public URL can create a second profile.
- The "Submitted a Landing Page form" event can start a welcome Canvas. It carries no field values.

Measure:
- In-app: `get_campaign_dataseries` gives `impressions` and button clicks. Clicks are not signups.
- Signups: ask them to make a segment on the subscription state or attribute the form writes, and read its size.

The person previews on mobile and publishes.

Source: https://www.braze.com/docs/user_guide/messaging/templates/in_app_message_templates/email_capture , https://www.braze.com/docs/user_guide/messaging/landing_pages/create_landing_pages , https://www.braze.com/docs/user_guide/messaging/landing_pages/tracking_users, checked 2026-12-22.
