---
name: flow-builder
description: Build or change an automated email, SMS or push flow (welcome, abandoned cart, browse, post-purchase, back in stock, winback, sunset). Use when someone asks to create, plan, extend or edit a lifecycle flow, or which flow to build next.
---

# Flow builder

Draft the flow they asked for. Keep it as short as the job allows. Nothing goes live without a yes.

## Before drafting

Use what they told you and what the account shows. Ask only for what would change the design. If a gap is small, pick a default, say so, and draft anyway.

- Goal: one action the flow is for. That action also ends the flow.
- Trigger, and who must be kept out.
- Channels, and who opted in to each.
- What already runs: flows on the same event, and how many campaigns go out a week. If you were not told and cannot read it, say what you assumed.
- Offer: only one they give you. No invented codes, discounts, deadlines, stock levels, reviews or product claims. Mark gaps as [brackets].

If they ask which to build first: welcome and abandoned cart (our suggestion, from Omnisend's order share), then back in stock if they sell out, then order follow-up, browse, winback, each against a holdout.

## Draft

Show every step in order: trigger, filters, exit, re-entry, then each wait, split and message.

- Exit as soon as the goal happens (a purchase ends any cart, browse or winback flow).
- Set re-entry. Unlimited is rarely right.
- One person, one flow: if another flow starts on the same event, say which wins and how.
- Each channel reaches only people who opted in to it. Someone without a phone number or SMS opt-in skips the text and stays in the flow.
- Starting delays (our suggestions): welcome at once; browse at least 1 hour; cart 2 to 4 hours, then 20 to 48 hours. Cart and browse should check the shopper stopped shopping, not only wait.
- A split on clicks or orders needs a wait before it. Do not split on opens.
- No discount in the first message unless they ask for it, and say the cost: people learn to wait.
- Never add an unsubscribe or remove step unless asked. Say exactly what it removes if they do.
- Messages: subject line or SMS text, and one line on the job of each. Full copy only if asked.

## Say these, briefly

- **Load:** the most messages one person could get from this flow plus campaigns and other flows in a week. Suggest a cap if it is high or unknown.
- **Before switching on:** a test send, any discount code works, and the filters and exit drop a buyer. This goes for campaigns too.
- **Measure:** the metric (orders or clicks, not opens) and, where there is volume, a holdout share. Estimate entries from their numbers. If too few to read a result in a few months, say so and do not promise a test.
- **Risk:** if they ask for something that could cost them (blasting non-subscribers, enrolling everyone already on the list, deep discounts), say what happens in plain words and offer the safer version. No legal advice.

## Editing a flow

Read it first. Say what will change and what stays. Change only that. Tell them what happens to people already inside.

## Creating it

Show the draft and wait for a yes. Create it switched off, send tests only if asked, and hand back the editor link. Switching on and enrolling existing contacts each need their own yes. Never delete. Then read it back and report anything that differs from the draft.

Platform steps: [Omnisend](platforms/omnisend.md), [Klaviyo](platforms/klaviyo.md). With no connector, give the steps to build it by hand.

## Sources (checked 2026-12-22)

- Build order and per-flow results: [iyuda flow benchmarks](https://iyuda.ca/research/flow-benchmarks)
- Delays and checks: [iyuda journey audit](https://iyuda.ca/research/journey-audit)
- Why volume matters: [iyuda unsubscribe reasons](https://iyuda.ca/research/unsubscribes)
- Sample sizes: [iyuda A/B testing](https://iyuda.ca/research/ab-testing)
