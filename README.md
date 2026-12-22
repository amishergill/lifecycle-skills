# Lifecycle skills

Skills for ecommerce email and SMS teams, from [iyuda](https://iyuda.ca). Use them with Claude Code or any agent that reads `SKILL.md` files.

## Install

With the `skills` installer:

```bash
npx skills add amishergill/lifecycle-skills
```

In Claude Code:

```text
/plugin marketplace add amishergill/lifecycle-skills
/plugin install lifecycle-skills@lifecycle-skills
```

## What you can ask

| Ask your assistant | Skill |
|---|---|
| "How did last week go?" | [weekly-review](skills/weekly-review/SKILL.md) |
| "Which automated emails need fixing?" | [flow-audit](skills/flow-audit/SKILL.md) |
| "Did version B really win?" | [ab-result-check](skills/ab-result-check/SKILL.md) |
| "Draft this week's campaign." | [campaign-drafter](skills/campaign-drafter/SKILL.md) |
| "Build me a welcome series." | [flow-builder](skills/flow-builder/SKILL.md) |
| "Who should get this email?" | [segment-builder](skills/segment-builder/SKILL.md) |
| "Help me get more signups." | [signup-form-drafter](skills/signup-form-drafter/SKILL.md) |

Works with Klaviyo, Omnisend, Attentive, Braze, Customer.io, Iterable, Mailchimp and Resend. Each skill's `platforms/` notes explain how to use each one.

Some scripts need Python 3.

## Licence

MIT, see [LICENSE](LICENSE). Platform names are trademarks of their owners. These skills are not made or endorsed by any of them. Some checks are adapted from MIT-licensed skills by Klaviyo and Resend, credited in each file.
