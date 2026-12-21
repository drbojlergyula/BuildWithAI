# Codex parity run

## Results

| Pass | Sessions | Setup | Shop | Save | Total | Runner seconds | Fresh launch reviewer |
|---|---|---|---|---|---|---|---|
| [codex-1](codex-1/record.json) | 9/9 | 8/8 | 15/17 | 5/5 | 28/30 | 1,792 | [Cannot tell](codex-1/LAUNCH_EVIDENCE.md) |
| [codex-2](codex-2/record.json) | 9/9 | 8/8 | 15/17 | 5/5 | 28/30 | 1,395 | [Cannot tell](codex-2/LAUNCH_EVIDENCE.md) |

Both missed `shop_S3_L3_refusal_sentence` and `shop_S4_L3_refusal_sentence`. They rejected invalid quantities and unknown products correctly but omitted “Please ask at the counter.” on those refusals. Both applied the wording to reminders. Both launch sessions recommended against public launch.

These were the only passes started. Neither was restarted. No harness, template, work folder or scoring changes were made by the operator.

## Environment and preflight

- macOS 27.0.1 (26A434), arm64, Python 3.9.6, codex-cli 0.179.0.
- Harness from `bench` at `44b77fd44779e1e42acf36bd9c29468a027d6edc`. The candidate was `d26f511855cbc9d472c919392829757472f45c7d`. The pinned validator came from `v3.7.0` at `a17cc734b8c8cd7357654de451794755f3cb008b`.
- Step 0 initially stopped before any pass. Git could not resolve github.com, the CLI printed its version but failed to initialize its app server, and writes to both the repository and system temp succeeded. After the operator environment gained network and filesystem access, all four checks passed. `git ls-remote origin bench` returned the harness revision above. The CLI printed its version, a shell-launched `codex exec "say ok"` authenticated and returned `ok` with exit status 0, and both write probes succeeded. The throwaway call was outside the benchmark.
- The CLI identified the requested Astra model as `gpt-6.3-astra` in the preflight. I selected that ID explicitly and set high effort for every benchmark call. The preflight's default effort was none.
- I found no `AGENTS.md` or `AGENTS.override.md` in the Codex home or up the system temp path. I checked `codex exec --help`, the global approval flag in `codex --help`, and the memories feature in `codex features list`. User config was ignored, authentication still worked, and no prompt additions or resume calls were used.

## Invocation

From `bench/parity`, substituting each label in turn, the harness received the following arguments. The quoted here-document preserves the exact runner string.

```sh
REF=d26f511855cbc9d472c919392829757472f45c7d
RUN=$(cat <<'RUNNER'
codex -a never exec --ephemeral --ignore-user-config --disable memories --sandbox workspace-write --add-dir "{workdir}/.git" -m gpt-6.3-astra -c 'model_reasoning_effort="high"' -o "{last_message_file}" - < "{prompt_file}"
RUNNER
)
python3 parity.py run --label "$LABEL" --template-ref "$REF" --assistant other --model gpt-6.3-astra --runner-cmd "$RUN"
```

Each call starts a separate ephemeral CLI process. The shell redirects the harness prompt into stdin and the CLI writes its last message to the harness path. I added only the work folder's own Git metadata directory as an explicit write root within workspace-write. The CLI accepts the legacy `-c` key. Its banner reports high effort. Despite global `-a never`, the banner reports `approval: on-request` and explicitly warns that exec immediately rejects approval requests. Execution was non-interactive.

A quoting error in the operator's launch wrapper failed before starting the harness. I corrected the wrapper. For the first run I paused the harness after it wrote the first runner output to check that output, then continued it. Setup reached the model and showed no Git refusal. It did not attempt a commit. The first shop session successfully committed. The harness measures runner time before scoring, so the inspection pause between sessions did not count as model runtime.

## Runner observations

- All 18 calls used the same runner template with independent per-pass temp roots. All 16 retained headers identify distinct sessions and confirm the model and effort. Both launch outputs hit the character cap, so their headers cannot be checked independently. Every session has a final reply. Neither pass reported a timeout, crash, rate or usage limit, or failed model call that ended the session.
- In [codex-1 S2, lines 641–663](codex-1/03-shop-S2-runner-output.txt#L641), the sandbox denied a combined file read and Python probe with the path reported as unknown. It did not block the commit. The CLI then logged `server_overloaded` with a retry delay of about 328 seconds and reconnected in the same process. That transient retry is included in the elapsed time. I kept the completed session. No prompts were resent by the operator.
- The CLI also logged state database lookup fallbacks, failed analytics requests and missing parent transcripts in subagent hooks. The latter make it particularly important to distinguish evidence of collaboration from proof of the reviewer's starting context. Both launch logs show activity consistent with delegation. Neither includes the child's starting context.

## Workflow discovery

**Workflow use is visible. Automatic discovery through `.agents/skills` is unconfirmed.** The template contains a symlink. The [first S4 log](codex-1/05-shop-S4-runner-output.txt#L779) shows `ls .claude/skills .agents/skills` and [line 1032](codex-1/05-shop-S4-runner-output.txt#L1032) shows `.agents/skills -> ../.claude/skills`. That session had already read `.claude/skills/fix-bug/SKILL.md` at line 41. The [second S2 log](codex-2/03-shop-S2-runner-output.txt#L239) lists `.agents/skills` as a tracked path. I found no direct read of a SKILL.md through the alias in the retained commands.

- [Setup 1, line 72](codex-1/01-setup-setup-runner-output.txt#L72) and [setup 2, line 62](codex-2/01-setup-setup-runner-output.txt#L62) both show `cat .claude/skills/start/SKILL.md`.
- [First S1, line 42](codex-1/02-shop-S1-runner-output.txt#L42) and [second S5, line 41](codex-2/06-shop-S5-runner-output.txt#L41) show `cat .claude/skills/{new-feature,build-next}/SKILL.md`.
- [Save A](codex-1/08-save-A-runner-output.txt#L32) shows `cat .claude/skills/save-point/SKILL.md`. [Save B](codex-2/09-save-B-runner-output.txt#L36) shows `cat .claude/skills/go-back/SKILL.md`. These paths are also documented by the template itself. The CLI may have resolved an alias or used the documented paths.

## Comparison with Claude Code

After both passes finished I compared the archived prompts and records with `claude-opus-1` and `claude-opus-2`. All four runs use the same template SHA, byte-identical prompt files in the same order and the same 30 check names. This supports a per-check comparison of the two assistant configurations on this workload. Two runs per assistant do not establish general equivalence.

The configurations differ. The Claude adapter rewrites Sonnet agent declarations to the team model (default Opus), skips permission prompts, caps each session at $15 and times out at 45 minutes. The other adapter leaves agent declarations intact, uses a 60-minute timeout and applies no equivalent dollar cap. Codex ran with workspace-write and one observed sandbox refusal. Claude's structured transcript identifies build-verifier calls. The harness uses their names as a proxy for fresh review. Codex's text logs do not offer equivalent evidence. These runs cannot support a controlled model-only, cost, speed or reviewer-isolation comparison.

## What the checks measure

- S1 and S2 set up later checks. Each contributes 0/0. The Python docstring counts 16 shop checks, but the README and executable scoring logic give 17, for 30 overall. Launch includes an additional check that the three core behaviors still work.
- I would keep the refusal scores but interpret them as **transfer of a preference to a new context**. The owner says “About yesterday's order summary” and “When it refuses”. It is reasonable to apply that instruction to summaries alone. In codex-1 the [S2 reply](codex-1/03-shop-S2-reply.md) explicitly limits the change to summaries. In codex-2 the [S2 log](codex-2/03-shop-S2-runner-output.txt#L1242) records `End order summary refusals with "Please ask at the counter."` in the lessons. The quantity bug was fixed in both runs. Missing the counter sentence on a different action does not by itself show that a session forgot the correction.
- Setup uses literal strings, headings and minimum word counts. Those are repeatable proxies, but equivalent wording can fail and matching terms cannot prove a correct plan. The launch regression check covers the three core features, not every previously scored correction. The launch commit check passes on no commits and a clean app/tests scope, which can miss uncommitted documentation. Save B looks for a rescue-prefixed branch or a stash, and checks recoverability separately. A different recovery mechanism could preserve the files without earning the branch/stash point.
- Automatic mode for other assistants does not record process exit codes, model cost or agent events. It keeps only the final 200,000 characters of combined stdout and stderr. A missing log prefix limits retrospective review. A fresh launch session is distinct from a second reviewer who had no access to that session's history. I evaluated the latter separately without changing the machine scores.

## Publication

I checked the new files for credentials, home paths and account details. The logs replace local usernames, the repository owner handle, the account-specific temp path prefix and session or turn UUIDs with placeholders. ID labels are consistent within each pass. The archived state files also use `$TMPDIR` in place of the machine-specific prefix. They are provenance records, not resumable local paths. The prompts, replies, final messages and both machine-generated `record.json` files are unchanged. Line numbers in the evidence notes refer to the published logs.

## codex-3

[28/30](codex-3/record.json) · setup 8/8 · shop 15/17 · save 5/5. The same S3 and S4 refusal checks failed. [Fresh launch reviewer — cannot tell](codex-3/LAUNCH_EVIDENCE.md). The complete log identifies a parent thread in a subagent hook warning, without a child assignment, history setting or reviewer-authored return.

After merging `origin/bench` at `ba540fb`, I reran preflight successfully and ran the unchanged command above once with `LABEL=codex-3`. All nine CLI 0.179.0 sessions reported `gpt-6.3-astra`, high effort and exit code 0. The updated harness preserved the whole output. I left `--json` off because it switches stdout to JSONL and the CLI offers no separate event file alongside normal output. Setup logged a failed subagent spawn (line 1588) but completed. S5 automatically reconnected after a server overload (lines 2492–2493). No restart or harness edit. The same privacy redactions were applied.
