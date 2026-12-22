---
name: campaign-drafter
description: Drafts or revises one email or SMS campaign as a draft, and plans its A/B test with a sample size before anything is sent. Use for "write a campaign", "draft our sale email", "set up a subject line test".
---

# Campaign drafter

Draft only. Sending or scheduling needs a clear yes, each time. Never delete.

## Ask first

What is being sent and why, which audience, and any offer, code, date or price. Never invent one. SMS and email go only to people opted in to that channel.

## Plan the test, if there is one

Get the usual click or order rate for this kind of send from their own recent results. Ask what lift would be worth acting on, then:

`python3 scripts/plan_size.py <baseline rate> <relative lift>`, for example `0.02 0.25`

Compare the number with the audience that can actually receive the send (our suggestion for the order):

- Audience at least twice the number: split test is possible.
- Smaller: say the test cannot show a gap that size. Offer one version, or a bolder change with a bigger expected lift.
- No usual rate available: say the size cannot be planned. Do not guess a rate.

Before drafting, write down: the one thing that differs, the metric (clicks or orders, not opens), the number per version and the date the result is read. An automatic winner that can only pick on opens or clicks is not the final answer for orders.

## Send time

Do not claim a best hour. Published studies disagree (https://iyuda.ca/research/send-times, checked 2026-12-17). Use their own past timing, or ask.

## Before handing over

Read the draft back and report: subject, preview text, sender, included and excluded audience, how many it reaches, send setting, and the test plan. An empty audience can mean everyone, so never leave it empty.

Platform steps: [Omnisend](platforms/omnisend.md), [Klaviyo](platforms/klaviyo.md). Without a connector, give the copy and settings to paste.
