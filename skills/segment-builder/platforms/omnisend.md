# Omnisend

1. `get_segments` to find an existing one.
2. `post_event_metadata_query` with category segments for the events and properties on this account.
3. `post_segments`: `name` and `conditionGroups` (groups are OR), each with `conditions` (AND) of `entity` (`contact` or `event`), `junction`, `filters`. Event filters need `name`, `operator` (`has`, `hasNot`), `count` and `value`. Limit 15 a minute.
4. Poll `get_segment_id` until `status` is `ready`, then `get_segments_segment_id_statistics` for `contactsCount`. A 409 means still building.
5. Emailable count: a segment with the same rules plus the email subscription status filter. Ask before creating this second one.

Order total field paths differ by store: Shopify `raw._total_price`, WooCommerce `raw._total`, BigCommerce `raw._total_inc_tax`, API `totalPrice`. Check which this store uses.
