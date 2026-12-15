# Write the brief

Assume the agent cannot see this conversation. If the request is already self-contained,
forward it as written. For a verbatim handoff, keep launch instructions separate from the
user's message.

## When context is missing

Include only the details the agent needs.

- **Goal.** State the outcome and acceptance criteria. Preserve choices the user left open.
- **Inputs.** Replace vague references like "the last report" with accessible paths or excerpts.
  Separate quoted material from instructions.
- **Constraints.** Specify relevant project rules, permitted actions, and any decision the user
  wants to make before work continues.
- **Output.** Say what to return, where to put it, and what evidence to include. Keep logs and
  prompt files outside the deliverables.

For example, a second opinion might need only one paragraph.

> Compare the two notices below. Flag changes to who can appeal, the deadline, or what an
> appeal must include. Quote the wording behind each finding. Reply here without editing files.

## Independent reviews and follow-ups

For independent reviews, give each agent the same sources and criteria. Share other agents'
conclusions only when asking for a critique or reconciliation.

On resume, identify the prior result, what changed, and which constraints still apply.
If starting a new session, supply any earlier context needed to interpret the update.
