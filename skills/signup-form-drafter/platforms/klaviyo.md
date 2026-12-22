# Klaviyo

Calls:
- `create_or_update_form`: draft embed form on a list, with a consent gap, an email field and a submit button. `get_form` to read back.

Traps:
- A version needs at least two steps (400 "Versions must have at least two steps"). Add a success step and set the button action to `next_step`.
- Static text is an `html_text` block. A `text` block is an input and needs `property_name`.
- Klaviyo adds default display triggers, including a 5 day timeout after close or submit. Read them back and report them.


If a create fails, give the copy and settings to build by hand.

Testing, after a yes to publish:

- Open the site in a private window. Klaviyo can hide a form from people who are known, have submitted it or closed it.
- Sign up with a new test address you control and check it reaches the list. With double opt-in it shows only after you confirm.
- Say which sites and pages show the form. With no URL rule it shows on every site using the account.
