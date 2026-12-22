# Iterable

Check which server is connected. Self-hosted:
1. `list_experiments`, then `get_experiment`: variants, `sizing` (test percentage, duration, sends per variant), conversion metrics.
2. `get_experiment_trends` for the test window only: both `startDateTime` and `endDateTime` (UTC), 31 days at most.
3. `get_experiment_totals` is lifetime and includes the winner send, so do not use it for the verdict once a winner has gone out. A missing count means 0.

Hosted: ask for the experiment by name, with dates, and per-variant sends and unique clicks or conversions for the test period.

If the response has no usable per-variant counts, or it is a journey experiment, ask for the figures from the app's Experiment Period view.

Traps:
- `isWinner` is not proof: Iterable's automatic pick ignores confidence. Run the check here.
- Experiment rates divide by total sends; campaign analytics divide by delivered. Do not mix them.
- Unique Purchases counts buyers, not orders or revenue.
- Triggered tests shift traffic toward the leader, so compare the same dates. "Winner found" is provisional until "Finished".
- `declare_experiment_winner` replaces the campaign template and cannot be undone. Do not call it from this skill.

Source: https://support.iterable.com/hc/en-us/articles/115000823186 , https://support.iterable.com/hc/en-us/articles/15906178005524 , https://github.com/Iterable/mcp-server/blob/main/TOOLS.md , https://api.iterable.com/api-docs, checked 2026-12-22.
