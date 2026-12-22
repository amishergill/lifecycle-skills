# Klaviyo

Calls:
- `create_flow`: list trigger, `time-delay`, `send-email` with status draft. `get_flow` with `additional_fields_flow=['definition']`.

Traps:
- The template is copied into the flow email under a new ID.
- Reply-to defaults to the sender address and smart sending is on.
- `reentry_criteria` may not show in the read-back. Check re-entry in the app and say it is unconfirmed.
- After deleting a flow, its template copy may not delete (409, still attached to the flow message).


If a create fails, give the person the steps to build by hand. Do not claim a flow was created unless you read it back.
