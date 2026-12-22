# Mailchimp

Turn on Write to draft. Turn on Send only for a test or a schedule. Each Write or Send returns a preview: show it and wait for a yes before confirming.

1. `mailchimp_get_lists`, `mailchimp_list_all_segments`, `mailchimp_get_templates`; take tone from `mailchimp_get_campaigns_id_content`.
2. `mailchimp_post_campaigns`: `type` (`regular`, `plaintext`, `variate`), `recipients` (`list_id`, `segment_opts`), `settings` (`subject_line`, `preview_text`, `title`, `from_name`, `reply_to`). This is a draft.
3. `mailchimp_put_campaigns_id_content`.
4. `mailchimp_get_campaigns_id_send_checklist`; fix every error.
5. Test, after a yes: `mailchimp_post_campaigns_id_actions_test`.
6. Schedule, after a separate yes: `mailchimp_post_campaigns_id_actions_schedule`, `schedule_time` in UTC on minute 00, 15, 30 or 45. Undo with `mailchimp_post_campaigns_id_actions_unschedule` at least 5 minutes before send time.

Traps:
- A/B needs Essentials or higher (one variable, up to 3 versions); multivariate needs Standard. Scheduling needs Essentials or higher.
- For a test, read the draft back. If the variations are missing, have the person set up the test in the app. Multivariate send-time tests: in the app only.
- The segment is normally evaluated at send time, so call the draft's reach an estimate.
- After a timed out create, list campaigns (`since_create_time`) before retrying.
- There is no immediate send, but a scheduled campaign will go out.

Source: https://mailchimp.com/developer/marketing/api/campaigns , https://mailchimp.com/developer/mcp/available-tools/core-catalog , https://mailchimp.com/developer/mcp/guides/permissions , https://mailchimp.com/help/schedule-or-pause-a-regular-email-campaign/ , https://mailchimp.com/help/about-ab-tests/, checked 2026-12-22.
