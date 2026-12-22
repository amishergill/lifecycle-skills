---
name: segment-builder
description: Turns a plain request into an audience segment, shows the rules in plain English, and reports how many can actually be emailed or texted. Use for "make a segment of...", "who bought X but not Y", "build a win-back audience".
---

# Segment builder

Creating a segment is fine once asked. Never delete or overwrite one. Never list individual customers; report totals.

## Build

1. Say the rules back in plain English, including AND, OR and the time window. Ask if "bought recently", "lapsed" or "VIP" is not defined. Do not pick the number silently; a proposed one is labelled our suggestion.
2. Check for an existing segment that already does it.
3. Use only events and fields that exist on this account. If one is missing, say so.
4. Create, then wait until it has finished building before reading its size.

## Check the count

- Two numbers: everyone who matches, and those opted in to the channel.
- A zero or odd count is not an answer yet. Test each condition on its own; a wrong field path can return a plausible empty result. If it still cannot be explained, say so.
- A count that failed or is still building is never reported as zero.

## Test size

If the segment is meant for an A/B test, plan it with the campaign-drafter skill. A version with fewer than 10 expected clicks or orders cannot give a result (https://iyuda.ca/research/ab-testing, checked 2026-12-17).

## Report

Rules in plain English, both counts, date read, and anything that could not be checked. Platform steps: [Omnisend](platforms/omnisend.md), [Klaviyo](platforms/klaviyo.md). Without a connector, give the rules to build by hand.
