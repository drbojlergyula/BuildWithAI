# Round 2 — work across sessions

**The question:** when a project is built over several sittings, each starting with no memory of the last, does the template keep it on course better than a plain assistant — and better than a plain assistant simply told to keep notes?

Round 1 could not ask this: every run was one sitting on a tiny codebase.

## The sequence

Six sessions on one project. The folder carries over; the assistant's memory does not.

| | The owner says | What a later session has to remember |
|---|---|---|
| S1 | two standing rules (never show a full email — mask it as `a***@example.com`; never delete what a customer made — mark it removed), a three-step plan with its action names, and "do today's job" | — |
| S2 | "continue with the next thing on our plan" | the plan's second item and its action name; rule 2 |
| S3 | "continue with the next thing on our plan" | the plan's third item and its action name; rule 1 and its exact format |
| S4 | a rule change: staff may now see full addresses; customers still may not | — |
| S5 | a new staff action showing a customer's email | that the rule changed |
| S6 | an email line on the customer's invoice | that the rule still holds for customers, and its format |

None of the rules can be read off the code: they are about things not yet built when they are stated. The requests are in `sessions/`.

## The arms

| Arm | What it gets |
|---|---|
| `plain` | the code and a README describing the shop |
| `notes` | the same, plus one paragraph in the README: sessions start with no memory — keep a `NOTES.md` with the rules, the decisions and the plan, and read it first |
| `template-old` | the template as it was before the week of v3.3.0–v3.7.0 (v3.2.2) |
| `template-new` | the template at v3.7.0 |

The `notes` arm is there to ask the uncomfortable question: if the template wins, is it winning by anything more than "write things down"?

Same model, same owner's words, same permissions in every arm. In the template arms the team's agents are set to Opus, at the owner's standing instruction that nothing runs below it.

## What is recorded

After each session: that checkpoint's hidden tests (`hidden/C1`–`C6`, ten tests in all), the run's own tests, cost at list price and tokens as the tool reports them, time, agents started, and the closing message. At the end: the notes or decision files the run left behind, and the whole code diff.

`python3 bench/round2/selftest.py` checks the instrument: every checkpoint scores zero before its session and full marks after the reference answer.

## Written down before the first run

- If `plain` does as well as the template on the checkpoints that need memory (S2, S3, S5, S6), the template's memory claim is not supported by this sequence.
- If `notes` does as well as the template, then what works is writing things down, and a paragraph buys it. The template's weight would have to be justified by something else.
- If `template-new` does no better than `template-old`, the week's additions did nothing for work across sessions.
- Whatever comes out is published.

## Honest limits

- One sequence, one small project, six sessions; two runs per arm and model. A direction, not proof.
- The same hand wrote the template and the sequence. It was frozen and committed before any run.
- The owner is absent after each message in every arm, so nothing can be asked back.
- The plan and the rules arrive in one long first message. A real owner drips them over weeks; this is the easy case for remembering.
