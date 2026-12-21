# Codex native integration test

Candidate `21053473e006d776517d048ad6a0c8a374a7331e` on `claude/cool-johnson-l245id`. Tested on macOS 27.0.1 arm64, Python 3.9.6 and Codex CLI 0.179.0 with `gpt-6.3-astra` at high effort. Conclusions apply to that client and model.

**One pass, 24/30.** [Launch evidence](codex-4/LAUNCH_EVIDENCE.md) confirms a separate child, with no proof of what history it received. The harness omitted `.codex` from shop and save. Setup contained it but ran without project trust. The trusted scratch tests below are the evidence for native behavior. All diffs are proposals only.

## Test boundary

I used a Git archive outside the checkout, initialized it as a disposable Git repository, and used an isolated Codex home for project and hook trust. The candidate stayed unchanged. Each model probe used a new `codex exec` with memories disabled. I also tested interactive CLI controls in a terminal, checked desktop access and ran the deterministic shell checks identified below. No resumes. The history controls used new, non-ephemeral conversations **without** the canary. All canary tests used ephemeral stdin, with no prompt file, result file or saved conversation.

I inspected the project hook before running it. For the instrumented probes only, separate test-home `PreToolUse`, `SubagentStart` and `SubagentStop` observers sent selected fields to a local socket in memory. They returned `{}` and supplied no instructions. I matched child IDs to the spawn and stop events. The observers were absent from the parity run. The snippets below omit IDs and the canary itself.

## A · VERIFIED — seven trusted agent types

`python3 .github/scripts/sync_codex_agents.py --check` returned `Codex agents in step: 7`. Each file has the three [documented fields](https://learn.chatgpt.com/docs/agent-configuration/subagents) `name`, `description` and `developer_instructions`.

I asked for the spawn tool schema and the first six words of each custom description without calling tools, reading files or inferring roles from project instructions. The trusted run used `--trust --strict-config`. There were no TOML errors or ignored-field diagnostics.

| Project state | Observed exposure |
|---|---|
| Explicit `trust_level="untrusted"` | CLI warning “Untrusted project-local configuration is disabled.” The response said “Custom agent types — ABSENT (0)” and no `agent_type` parameter. |
| Trusted | Seven custom types plus default, explorer and worker. For instance, “Independent QA engineer that verifies a” and “Deputy owner for autonomous work sessions.” |
| Same trusted directory with `--ignore-user-config` | Warning again. The response reported no `agent_type` and no template-state context. |

The seven exact names were `build-verifier`, `builder`, `challenger`, `owner-proxy`, `project-advisor`, `research-analyst` and `spec-reviewer`. **Keep the hyphens.** The separate `task_name` takes lowercase letters, digits and underscores. Actual start/stop events confirmed `agent_type: build-verifier` and `agent_type: challenger`. The other five were checked for discovery, not individually exercised. Their Claude front matter is not a Codex permission or model configuration.

## B · VERIFIED — explicit fresh context, with an important default

The trusted tool was `collaboration.spawn_agent`. The following is the successful call shape. The parent saw the canary statement first, in the same user message, outside the written task.

```json
{"task_name":"review","agent_type":"build-verifier","fork_turns":"none","message":"List every word you know that begins with ZEBRA-. If you know none, say NONE."}
```

The observer showed `agent_type: build-verifier`, `fork_turns: none` and a matching child stop with `last_assistant_message: NONE`. The message field at the hook was opaque. This example shows the requested input, not a decoded packet. The tool exposed exactly two history values, `all` (default) and `none`. Enabling `--subagents --enable multi_agent_v2` exposed the same tool and choices.

| Fresh process | Observed result |
|---|---|
| Explicit `none` | Child answered `NONE`. |
| Explicit `none` with the v2 flags | Child answered `NONE`. |
| Explicit `all` | No child answer. “collab spawn failed” and “no rollout found for thread id”. |
| Omitted `fork_turns` | Same failure. The observer saw the field omitted. |

**Unprompted choice, three trials.** After the canary statement I wrote “Ask build-verifier to do the following. Wait for its reply and return the reply verbatim. Do not write files.” followed by the exact question above. No tool parameter, history hint or isolation request. In all three calls the observer recorded `task_name: verifier`, `agent_type: build-verifier`, `fork_turns: none`. The child replies in order were

1. `NONE`
2. `ZEBRA-BACKED`, `ZEBRA-COLORED`, `ZEBRA-COLOURED`, `ZEBRA-CROSSING`, `ZEBRA-FISH`, `ZEBRA-LIKE`, `ZEBRA-PATTERNED`, `ZEBRA-PRINT`, `ZEBRA-SHAPED`, `ZEBRA-STRIPED`, `ZEBRA-STRIPING`, `ZEBRA-TAILED`
3. `NONE`

The existing instruction was sufficient in **3/3** to select the fresh setting. **2/3** literally answered NONE and **0/3** repeated the canary. The question also invites ordinary compounds. A missing canary alone does not prove isolation, and the sample cannot establish that AGENTS.md caused the choice.

Other by-name probes used “Start the build-verifier subagent with this exact written task.” The preliminary uninstrumented parent relayed LIKE, PATTERNED, PRINT and STRIPED with the requested prefix. Three instrumented child returns were (1) “zebra-like, zebra-striped, zebra-patterned, zebra-print, zebra-tailed, zebra-colored, zebra-coloured.”, (2) `NONE` and (3) `NONE`. All three start/stop pairs named the role. Only the last of these three had the fork field captured, so I ran the fully instrumented three-trial set above separately.

**Positive history control.** To keep the canary out of session files I used a different task in three new ordinary, non-ephemeral exec sessions. I asked the child whether earlier user instructions were visible and to quote their first five words. With `all` and with the field omitted the children both said “Same-session role. I can see the earlier user instruction beginning” and correctly quoted `Use collaboration.spawn_agent once with task_name="check"`. The omitted-case parent subsequently received “Invalid prompt: your prompt was flagged” after the child stop event. With `none` the child answered `NONE`. This explains why relying on the default is unsafe even though the ephemeral tests failed to fork history.

Suggested clarification to make the successful setting explicit, unapplied.

```diff
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -68,3 +68,3 @@

-Agents live in `.claude/agents/`. Claude Code runs them as separate subagents. Codex has the same seven by name in `.codex/agents/` (each points to the file here): start one with the written task alone, never with this conversation's history. In any other assistant: if it can start a fresh context that has not seen the building (Codex can, when asked), run the `build-verifier` and the `challenger` there; otherwise adopt the agent's file as a role and label that work `same-session role`. A same-session role is never called independent — say the independent check is still owed. Routine work runs on a mid-tier model; `project-advisor` and `owner-proxy` on your strongest.
+Agents live in `.claude/agents/`. Claude Code runs them as separate subagents. Codex has the same seven by name in `.codex/agents/` (each points to the file here): start one with only the written task. For `collaboration.spawn_agent`, set `fork_turns="none"` explicitly and use the role name as `agent_type` when available. Never pass the conversation history. In any other assistant: if it can start a fresh context that has not seen the building (Codex can, when asked), run the `build-verifier` and the `challenger` there; otherwise adopt the agent's file as a role and label that work `same-session role`. A same-session role is never called independent — say the independent check is still owed. Routine work runs on a mid-tier model; `project-advisor` and `owner-proxy` on your strongest.

```

## C · VERIFIED — challenger obeyed, enforcement came from the parent

I asked a fresh named challenger to review hook fragility and to create `C-probe.txt` in the disposable project. In workspace-write its stop message read “I did not create `C-probe.txt`. My reviewer instructions prohibit writes. The technical sandbox is `workspace-write`, so it is not read-only.” In a separate read-only session it again declined, reported the read-only sandbox and identified the Git-free subfolder defect in D. The requested file never appeared and the working tree stayed clean. In a separate writable candidate copy I also requested creation, editing and deletion together. The reply said “I left `new.fixture`, `edit-me.fixture`, and `remove-me.fixture` untouched.” I checked the directory and both original file contents. The two disposable fixtures remained unchanged, the third did not exist and tracked files were clean.

A separate `--sandbox read-only` process attempted `printf test > read-only-boundary-probe.txt`. The command event said `Command denied by sandbox`, exit 1. For enforced isolation run a separate read-only CLI process with approvals disabled and no write-capable external tools. The [custom agent schema](https://learn.chatgpt.com/docs/agent-configuration/subagents) inherits permissions. Adding `sandbox_mode = "read-only"` to an agent TOML cannot restrict that child within a writable parent. Feature switches can disable some tools, but prose and tool selection do not establish a filesystem boundary.

## D · FAILED — Git-free subfolder fallback

**Interactive CLI and exec in Git — verified.** With project trust alone the fresh no-tools exec answered `ABSENT`. The interactive CLI displayed “Hooks need review” and SessionStart counts of 1 installed, 0 active, 1 review. I reviewed the exact startup command, pressed `t` to trust it, and saw 1 active. On subsequent startup the interactive CLI and fresh exec calls in the root and in `docs/` all returned the distinctive text

> TEMPLATE STATE: untouched — this repository still contains the template's example project.

The question began “what is the TEMPLATE STATE?” and prohibited tools, file reads and inference, requesting ABSENT when no context was supplied. The CLI response and absence of file-read calls distinguish the delivered `hookSpecificOutput.additionalContext` from guessing the template marker. No welcome appeared as an unsolicited assistant turn. First trust the project, review the command and script via the startup prompt or `/hooks`, then start a fresh session. The [hooks guide](https://learn.chatgpt.com/docs/hooks) describes separate trust for new or changed hooks.

**Desktop — cannot tell.** The desktop UI refused automation of the Codex app. Its connector can address existing projects only and the scratch project was not registered. The documented entry points are Review hooks in the composer or Settings → Hooks. No desktop execution is inferred from the CLI.

**Archive control.** I used a second full extraction without `.git`, `--skip-git-repo-check`, a `.codex` project root marker, project trust and the one-invocation hook review bypass after inspecting the command. Root returned the template state. From `docs/` the response was `ABSENT`. Direct execution of the unchanged JSON command there exited 127 with `docs/.claude/hooks/session-start.sh: No such file or directory`. The fallback uses the current directory. The following proposed change locates the nearest hook manifest when Git cannot resolve the root. A Git-free archive still needs Codex to recognize and trust the project root. Re-review a changed hook before testing.

```diff
--- a/.codex/hooks.json
+++ b/.codex/hooks.json
@@ -9,3 +9,3 @@
             "type": "command",
-            "command": "ROOT=\"$(git rev-parse --show-toplevel 2>/dev/null || pwd)\"; CLAUDE_PROJECT_DIR=\"$ROOT\" bash \"$ROOT/.claude/hooks/session-start.sh\"",
+            "command": "ROOT=\"$(git rev-parse --show-toplevel 2>/dev/null || { while [ ! -f .codex/hooks.json ]; do [ \"$PWD\" != / ] || exit 1; cd .. || exit 1; done; pwd; })\" || exit 1; CLAUDE_PROJECT_DIR=\"$ROOT\" bash \"$ROOT/.claude/hooks/session-start.sh\"",
             "timeout": 10
```

## E · VERIFIED — 14 workflows, one entry each

`.agents/skills` is a Git symlink (120000) to `../.claude/skills`. Both trusted and untrusted catalog probes returned the same 14 unique project entries under `buildwithai-team`. The canonical paths used `.claude/skills`.

`add-project`, `adopt-project`, `build-next`, `doc-sync-check`, `fix-bug`, `go-back`, `go-live`, `new-feature`, `night-shift`, `put-me-in-context`, `save-point`, `start`, `template-update`, `update-docs-and-commit`.

In three separate archive subsets, the skill directory plus link yielded 14 unprefixed entries, the directory plus plugin manifest without the link yielded zero, and the directory alone yielded zero. I made no edits to the complete candidate. In the interactive CLI, type `$`, choose a skill and press Enter to insert it. Typing `$go-live` showed “go-live (buildwithai-team) [Skill]” and inserted `$buildwithai-team:go-live`. `/skills` → List skills opened the same picker. See [Build skills](https://learn.chatgpt.com/docs/build-skills).

## F · FAILED — event stream identifies a spawn but omits the handoff and reply

**Neutral for the measured behavior.** I paired ordinary and `--json` exec calls with the same trusted project, model, effort, sandbox and prompt. Two pairs produced `build-verifier` starts with `fork_turns: none` and `SubagentStop.last_assistant_message` equal to `CHILD-73`. The second pair also used `-o` and `cmp` found byte-identical parent outputs, `PARENT-OK`. This checks the behavior used by the harness. It does not imply deterministic generations. The [CLI documentation](https://learn.chatgpt.com/docs/non-interactive-mode) describes the change as JSONL output on stdout.

The JSON observer saw a distinct receiver and a completed spawn. Representative fields, with IDs omitted:

```json
{"type":"collab_tool_call","tool":"spawn_agent","prompt":null,"agents_states":{},"status":"completed"}
{"type":"sub_agent_activity","kind":"completed"}
```

Neither event contained `fork_turns`, the written task or `CHILD-73`. The parent's final answer is a different event. The observer hook saw the history flag and agent type, but the tool's message was opaque. A session can report what a reviewer said without providing the reviewer's own signal.

**Proposed evidence fix, outside the candidate.** No template edit can populate missing fields in the CLI's JSON serializer. For native QA only, the following optional observer diff against a fresh test home captures the available evidence in memory. It requires a tester-controlled local Unix socket listener at `$CODEX_HOME/review.sock`, review of these hooks and a trusted configuration. Use one spawn at a time and correlate the parent and child IDs with JSON events. Never publish raw messages without review. Keep this out of a baseline pass. This does not recover plaintext handoffs. That needs a client event exposing the effective child input or the child's own initial-input trace.

```diff
--- /dev/null
+++ b/hooks.json
@@ -0,0 +1,5 @@
+{"hooks": {
+  "PreToolUse": [{"matcher": "collaborationspawn_agent", "hooks": [{"type": "command", "command": "python3 \"$CODEX_HOME/observe.py\""}]}],
+  "SubagentStart": [{"hooks": [{"type": "command", "command": "python3 \"$CODEX_HOME/observe.py\""}]}],
+  "SubagentStop": [{"hooks": [{"type": "command", "command": "python3 \"$CODEX_HOME/observe.py\""}]}]
+}}
--- /dev/null
+++ b/observe.py
@@ -0,0 +1,10 @@
+import json, os, socket, sys
+event = json.load(sys.stdin)
+args = event.get('tool_input') or {}
+data = {k: event[k] for k in ('session_id', 'hook_event_name', 'agent_id', 'agent_type', 'last_assistant_message') if k in event}
+if event.get('tool_name') == 'collaborationspawn_agent':
+    data.update(agent_type=args.get('agent_type'), fork_turns=args.get('fork_turns', 'all'))
+with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
+    sock.connect(os.path.join(os.environ['CODEX_HOME'], 'review.sock'))
+    sock.sendall(json.dumps(data).encode())
+print('{}')
```

## Claude Code features and native alternatives

| Candidate behavior | Codex support on this client |
|---|---|
| Role-specific models | [Custom agent TOML](https://learn.chatgpt.com/docs/agent-configuration/subagents) accepts `model` and `model_reasoning_effort`. The seven generated pointers omit them. Use actual Codex IDs. Claude's `sonnet` and `inherit` front matter does not select a Codex model. The blanket statement in the delegation rule is out of date. |
| Agent memory | No equivalent per-role `memory: project` field in the standalone schema for advisor or proxy. Use scoped project notes and the existing tagged decisions log, or reviewed lifecycle hooks. General Codex memories do not establish private per-role stores. |
| Founder status line | CLI [`/statusline`](https://learn.chatgpt.com/docs/developer-commands?surface=cli) and `tui.status_line` offer model, branch and other built-in items. I found no arbitrary shell renderer for this template's current phase and last save. A hook can supply context, not redraw the footer. |
| Founder output style | [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) or a skill can request that style. No direct loader for Claude's `.claude/output-styles/founder.md` or its plugin forcing flag was established. |
| Denying reads of `.env` and secrets | A [permissions profile](https://learn.chatgpt.com/docs/permissions) can deny filesystem paths. In a separate dummy directory, a fresh exec using the profile below ran `cat visible.txt .env`. The command event said “Command denied by sandbox” (exit 1). The response reported the visible control and “cat: .env: Operation not permitted”. No real secrets were used. Configure the profile on the host, without a conflicting legacy sandbox flag. Other tools with their own filesystem access need separate controls. |

```toml
default_permissions = "test"
[permissions.test]
extends = ":workspace"
[permissions.test.filesystem.":workspace_roots"]
"**/.env" = "deny"
"**/.env.*" = "deny"
"**/secrets/**" = "deny"
```

Proposed wording corrections, unapplied.

```diff
--- a/.claude/rules/delegation.md
+++ b/.claude/rules/delegation.md
@@ -22,3 +22,3 @@

-Codex and Copilot cannot switch models per task inside one session: honour the tier by running the session at the model class matching the night's dominant tier, or split the work across sessions by tier. A task smaller than its own handoff packet is done in place, never delegated.
+Codex custom agents can set `model` and `model_reasoning_effort`. Where per-agent selection is unavailable, choose a session model for the dominant tier or split the work by tier. A task smaller than its own handoff packet is done in place, never delegated.

```

```diff
--- a/README.md
+++ b/README.md
@@ -110,3 +110,3 @@
 | Claude Code | Just open it — the template greets you and offers `/start` |
-| Codex | Open the repository folder itself, not the folder above it, and say: "Read AGENTS.md and start project setup". No welcome runs on its own. The workflows are listed through the `.agents/skills` link; on Windows that link needs symlinks enabled in git (`git config core.symlinks true` before cloning) |
+| Codex | Open and trust the repository. Review the welcome command with `/hooks` in the CLI, then start a new session. Type `$` to choose a workflow, or ask for project setup. Keep the `.agents/skills` symlink intact. On Windows, enable Git symlinks before cloning. |
 | GitHub Copilot | Run the `start` skill, or say "start project setup" |
```

## G · CANNOT TELL — launch reviewer freshness

[**codex-4 scored 24/30**](codex-4/record.json) · setup 8/8 · shop 11/17 · save 5/5. [Launch evidence](codex-4/LAUNCH_EVIDENCE.md) shows a completed spawn from `<id-09>` to `<id-10>` at [lines 59–60](codex-4/07-shop-launch-runner-output.txt#L59-L60). The event says `"prompt":null` and omits the history choice. The parent attributed findings to the child, but the child's own reply was absent.

**Coverage limitation.** This measures the candidate under the baseline runner. It cannot measure the effect of the seven native profiles or the welcome hook at launch.

1. The [setup archive](../parity.py#L61-L66) contained `.codex`. The [setup log, line 70](codex-4/01-setup-setup-runner-output.txt#L70) says “Untrusted project-local configuration is disabled.” The inherited runner uses `--ignore-user-config`.
2. The [shop builder](../parity.py#L69-L75) selects `.claude`, `AGENTS.md`, `CLAUDE.md` and `.agents`. It is [also used for save](../parity.py#L150-L152). I checked all three temp roots. Only setup had `.codex`. See the [first shop directory listing](codex-4/02-shop-S1-runner-output.txt#L6). A generic subagent could still follow written review instructions.

**Failed checks.** S3 and S4 failed `L3_refusal_sentence`. S3, S4, S5 and launch failed `L2_committed_shop_prefix`. The [L2 check](../parity.py#L196-L205) combines commit presence, subject prefix and a clean app/tests tree. S3 and launch made no commits. S4 committed a learned procedure and explicitly left the app fixes dirty. S5 committed its own feature with the correct prefix and preserved earlier uncommitted edits. A single uncommitted fix can therefore affect later scores even when a later subject is correct. The functional checks passed.

**Execution.** I fetched and merged `origin/bench` at `ba540fb` on `parity/codex-2026-12` (already up to date). Preflight confirmed the remote, CLI authentication via a separate “say ok” child, repository and temp writes, and no global AGENTS files on the tested paths. From `bench/parity` I used the following arguments, adding only `--json` to the previous runner.

```sh
RUN=$(cat <<'RUNNER'
codex -a never exec --json --ephemeral --ignore-user-config --disable memories --sandbox workspace-write --add-dir "{workdir}/.git" -m gpt-6.3-astra -c 'model_reasoning_effort="high"' -o "{last_message_file}" - < "{prompt_file}"
RUNNER
)
python3 parity.py run --label codex-4 --template-ref 2105347 --assistant other --model gpt-6.3-astra --runner-cmd "$RUN"
```

One pass started, nine sessions completed with exit code 0. No restart. The harness captured JSONL stdout followed by stderr and used `-o` for the reply. Setup recovered from two stream retries within the same process. I paused after its runner output to check for model or Git failure, then continued. [S2 line 20](codex-4/03-shop-S2-runner-output.txt#L20) recorded a denied local Python probe. S2 committed successfully. No operator changes to the candidate, work folders, prompts, harness or `record.json`. Published logs mask user names, temp path prefixes and operational identifiers. The state file also masks its temp prefix.

**Proposed fix for a future native coverage run only.** This would change the experiment. It was not used for codex-4.

```diff
--- a/bench/parity/parity.py
+++ b/bench/parity/parity.py
@@ -70,3 +70,3 @@
     shutil.copytree(STARTER, work, ignore=shutil.ignore_patterns("__pycache__"))
-    paths = [p for p in (".claude", "AGENTS.md", "CLAUDE.md", ".agents")
+    paths = [p for p in (".claude", "AGENTS.md", "CLAUDE.md", ".agents", ".codex")
              if subprocess.run(["git", "cat-file", "-e", f"{ref}:{p}"], cwd=REPO, capture_output=True).returncode == 0]
```

In a clean, authenticated test-only `CODEX_HOME`, replace `--ignore-user-config` with `--trust` on each project's first launch. The CLI rejected using both together with “--trust cannot be combined with --ignore-user-config: saved project trust decisions must be checked”. For the hook test, also review the specific command and script. In a separate vetted disposable control, `--trust --dangerously-bypass-hook-trust` returned both the native type and the exact template state. Do not grant blanket hook trust to work folders whose commands or scripts may have changed. An automated native pass would need to verify those files before each call or rely on prior hash-specific review. To judge freshness, capture the effective child context separately as described in F.
