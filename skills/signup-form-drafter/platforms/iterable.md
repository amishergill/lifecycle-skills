# Iterable (build by hand, no tool creates forms)

Draft the HTML and copy. In the app: Audience > Lists > pick a static list > Signup Form gives basic email-only HTML with its form action. It is for email or hybrid projects, not userID projects.

- Self-hosted: `get_lists` to choose the list. Hosted: ask which static lists exist.
- The person copies the action from Iterable's generated code into your HTML. Never put a server-side API key in a page.
- A popup, its display rules and its view tracking are set up in their site tool.
- Check for a welcome journey (`get_journeys`, or ask) and say if none is on.

Measure: views from the site tool, signups from the list. `get_list_size` (5 a minute) returns the list total, so note it before launch and subtract later; this is net of removals.

The person previews on mobile and publishes. Publishing needs their clear yes.

Source: https://support.iterable.com/hc/en-us/articles/207914276 , https://api.iterable.com/api-docs , https://github.com/Iterable/mcp-server/blob/main/TOOLS.md, checked 2026-12-22.
