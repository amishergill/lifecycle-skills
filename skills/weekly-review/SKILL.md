---
name: weekly-review
description: Compares last week's email and SMS results with the week before and says which changes are bigger than chance. Use for a weekly performance review, a Monday report, or "why did our numbers drop".
---

# Weekly review

## Get the numbers

Two full weeks, same days, not including today. For each week: sent, unique clicks, attributed orders, attributed revenue, unsubscribes, spam complaints. Per campaign and flow as well as totals. Counts, not rates: work rates out from counts and never average them.

Ask for, or read, the attribution window and whether it changed. A read that failed is shown as failed, never as zero.

How to get them: [Omnisend](platforms/omnisend.md), [Klaviyo](platforms/klaviyo.md).

## Test each change

`python3 scripts/ab_check.py "Before:sent=N,clicks=N,orders=N,unsubs=N,complaints=N" "After:sent=N,clicks=N,orders=N,unsubs=N,complaints=N" --split <sent before>,<sent after>`

Before is the earlier week. The split is the two sent totals, because weeks are not meant to be the same size. If code cannot run, say the changes are untested.

- "no clear difference" or "not enough data": report the numbers and say it is normal variation or too little to judge. Do not explain it.
- A real change: the two weeks held different emails to different people, so it says something changed, not why. Check what differed (which campaigns, audiences, flows, volume) before offering a cause.
- Revenue has no test from totals. Show it, and say if one or two orders or one campaign carry it.
- Opens are not used to judge anything.

## Watch for

- Last week is still collecting orders, so its revenue reads low next to the week before. Compare at the same age, or say so.
- A campaign week against a no-campaign week is not a like for like comparison. Show campaigns and flows apart.
- Spam complaints: Gmail asks for below 0.10% and never 0.30% or more, as shown in Postmaster Tools ([Gmail sender guidelines](https://support.google.com/mail/answer/81126), checked 2026-12-22). The sending platform's figure leaves Gmail out.

## Report

Under 200 words plus one small table. In this order: anything that needs action today; what changed beyond chance; what did not; one next step. Do not send, pause or edit anything.
