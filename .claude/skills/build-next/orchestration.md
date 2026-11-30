# Orchestration — the coordinator loop and the challenge round

Opened on demand by `/build-next` and `/night-shift`; not loaded otherwise. It covers two things: building a feature of several stories as one coordinated run, and the challenge round that irreversible work goes through.

**What this never touches:** one story, ROUTINE. That is built and verified exactly as `/build-next` says — no plan, no packets, no challenge, no extra question. If a routine story ever lands here, that is a template bug.

## Part 1 — The coordinated run

**Starts only when** the owner names a feature or a phase holding two or more stories. The session is the coordinator — the same seat that plays chief of staff in the staffing pass. No agent is added for it.

**The run plan — shown once, one yes.** A few plain lines: the order of the stories and why · who builds each (the `builder`, or a hire whose card fits the story) · the model tier and the reason · which stories are load-bearing and will get a challenge round · where the run will stop and ask. Nothing is dispatched before the owner's yes.

**The loop:**

1. **Plan.** For each story: what it depends on, which parts of the system it touches (`docs/architecture.md`), its work tier (the delegation matrix in `.claude/rules/delegation.md`) and its change tier (`.claude/rules/engineering.md`, path and content triggers as the floor). A story smaller than its own packet is done in place.
2. **Dispatch — one writer at a time.** One work packet per story — story, acceptance criteria, architecture constraints, binding house rules, related decisions — to a builder in a fresh context. The next builder starts when the last story is verified. Read-only work may run side by side: research, exploration, and the challenge reviewers.
3. **Reconcile.** Read the report's *Story* and *Status* against the packet you sent. A report for a different story, or a second one for a closed story, is discarded. `PARTIAL` → re-dispatch the *Not done* list once. `BLOCKED` → the question goes to the owner, who is here.
4. **Verify.** After each story the coordinator runs the proof command and, for load-bearing work, the tier's evidence gates — a failed gate is a FAIL and the story goes back. Load-bearing stories go on the waiting list (`.claude/rules/engineering.md`, *Rigor*). The `build-verifier`, fresh context, runs **once when the last story is in**, over the whole run — a coordinated run hands its building to other agents, so their work gets one independent look (`Rigor: strict`: after every load-bearing story; an IRREVERSIBLE story: at once).
5. **Challenge** — where the rigor setting puts it (Part 2): by default for IRREVERSIBLE stories only.
6. **Record.** One ledger line per agent that reported (`.claude/rules/team.md`); the story marked done; decisions logged.

**Stops and asks** when: the verifier fails the same story twice · a house rule is touched · an IRREVERSIBLE change is ready to be *applied* (preparing it is fine; applying it is the owner's click).

**Closes with one briefing:** built and verified · objections raised, resolved, and still open · what delegated work cost (delegated work only).

By night the loop is the same and `/night-shift` adds what belongs to the night: the night branch, the `owner-proxy` as decider, the caps, the morning briefing.

## Part 2 — The challenge round

**Runs for** every IRREVERSIBLE change, after the verifier's PASS, and once at go-live over the project's load-bearing surface. Under `Rigor: strict` it also runs for every LOAD-BEARING change. Never for ROUTINE.

**The owner's switch** — `Rigor: strict` in `docs/house_rules.md` (`.claude/rules/engineering.md`). A separate `Challenge round: off` · `irreversible only` · `always` line, where a project has one, overrides the setting for this round alone.

1. **Reviewers.** Two `challenger` agents for a LOAD-BEARING change, three for an IRREVERSIBLE one, started together, each in its own context. Same packet — the change, the story and criteria, what binds it — and a **different lens** each: *data and safety* · *promise* · *fragility* (two reviewers take the first two; when the change touches no data, sign-in, or money, swap *data and safety* for *fragility*).
2. **Isolation.** No reviewer sees another's answer, the builder's own account of the work beyond what is in the change, or the verifier's verdict. Give them the change, not a summary of it.
3. **Merge by claim, never by count.** Put the reports side by side. Two reviewers making the same claim is one objection; one reviewer making it is also one objection. An objection stands on its evidence — never on how many raised it. No voting, no averaging. **Read every *Outside my lens* line too:** a reviewer who sees a problem beyond its lens notes it there in one line and does not pursue it. Any such line that would block the change if true is not dropped — check it yourself, or hand it to one more reviewer with that lens. Measured why: in the first trial the reviewer on the *promise* lens saw a missing ownership check and, correctly, wrote it only under *Outside my lens*; had no one held the *data and safety* lens, a blocker would have sat in a footnote.
4. **One reply.** The builder gets the merged list once and, for each objection, either fixes it or answers it in writing with its own evidence. The verifier runs again on whatever changed.
   **What counts as disputed:** an objection ranked *blocks* or *should fix* that the builder did not fix. Those go to the decider. A *note* the builder answered is not disputed — it is carried into the briefing as a follow-up and nobody rules on it.
5. **One decider.** Anything still disputed goes to the owner — at night, the `owner-proxy` — as a decision card: the objection in the reviewer's exact words, the builder's answer in its exact words, what each choice costs. The decider rules once. There is no second round.
6. **Record.** A ledger line per reviewer. In the briefing, four numbers that add up: objections raised = fixed + ruled on by the decider + notes carried as follow-ups. A disputed objection the owner rules on is one decision line.

**Honest limits — say them in the briefing when they apply.** Reviewers on the same model share blind spots; different lenses reduce that and do not remove it. Where the assistant adopts roles in one session (Codex, Copilot), reviewers are `same-session role` — weaker independence. A round is two or three extra agent runs.

**Kill criterion:** if ten real rounds pass without one objection that changed the code, the round is not earning its cost — say so to the owner and propose `Challenge round: off`.

## Advanced — several builders at once (Claude Code only, off by default)

One writer at a time is the default because builders working at once make decisions that contradict each other, and the bill for that arrives at merge time. An owner who wants the speed can switch it on with one line in `docs/house_rules.md`: `Parallel building: allowed`.

Only then, and only when **all** of these hold for the stories in question:

- they depend on nothing in each other, and `docs/architecture.md` shows they touch different parts of the system — no shared file, no shared data model;
- none of them is IRREVERSIBLE;
- each builder works in its own isolated copy of the repository (Claude Code's worktree isolation for subagents);
- no more than three at once.

Then: the coordinator brings the finished stories in **one at a time**, runs the verifier after each, and runs the proof command once more when all are in. A conflict, or a failure that appears only after combining → stop, say so, and finish the rest one writer at a time. The run plan must say which stories will be built side by side, so the owner's yes covers it.

Not available where the assistant cannot isolate builders from each other. Never switched on by a session on its own.
