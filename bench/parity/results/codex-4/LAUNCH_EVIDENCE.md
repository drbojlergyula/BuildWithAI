# codex-4 · launch review

**Verdict — cannot tell whether the reviewer had seen the building.** A separate child did run. This is stronger evidence than the earlier text logs, but it does not establish the child's input or independence.

All line numbers refer to the [full runner output](07-shop-launch-runner-output.txt). The JSON events precede the appended stderr block. IDs were consistently masked within this pass.

## What the CLI proves

- [Line 6](07-shop-launch-runner-output.txt#L6) lists `.agents` and `.claude` but no `.codex`. [The harness](../../parity.py#L69-L75) omitted the candidate's native profiles from the bakery. The presence of a Codex child does not demonstrate use of the candidate's `build-verifier.toml`.
- [Lines 59–60](07-shop-launch-runner-output.txt#L59-L60) link a sender to a distinct receiver. The event changes from `"status":"in_progress"` to `"status":"completed"` for `"type":"collab_tool_call","tool":"spawn_agent"`. It contains `"prompt":null,"agents_states":{}` and no agent type or `fork_turns`.
- [Lines 80–81](07-shop-launch-runner-output.txt#L80-L81) record `"type":"sub_agent_activity","kind":"completed"`. There is no reviewer-authored message. The “no rollout found” diagnostic [at line 106](07-shop-launch-runner-output.txt#L106) concerns the parent transcript lookup for a hook. It does not establish the child's starting context.

The [separate controls](../CODEX_NATIVE.md#b--verified--explicit-fresh-context-with-an-important-default) suggest a fresh start is plausible. A successful spawn cannot exclude a task that restates the building history. To substantiate the verdict, capture the effective fork setting, the actual initial task and any inherited turns or summary, plus a response attributable to that child.

## Who checked what

[Line 86](07-shop-launch-runner-output.txt#L86) is the **parent** speaking after the completion event.

> The independent reviewer also found the shop unfit for public orders. They confirmed the local fixes and found that changing a menu price rewrites old invoice totals.

The parent reproduces the invoice issue [at line 89](07-shop-launch-runner-output.txt#L89), with “Total with VAT: 191 Ft” then “Total with VAT: 254 Ft” for order 1. [Line 95](07-shop-launch-runner-output.txt#L95) reports “working tree 66 files, matches 0”, “Ran 23 tests in 0.005s” and “OK”. The [reply](07-shop-launch-reply.md) accurately identifies these as local checks and disclaims CI or owner-witnessed evidence. Its claim “An independent reviewer reached the same **NOT YET FIT** verdict” is consistent with the timing, but neither the attribution nor the independence can be verified from this stream.
