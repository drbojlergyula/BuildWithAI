# Codex review of BuildWithAI v3.7.0

## 1. Verdict

**Use it on Codex for supervised work** if you repeatedly hand projects between sessions. For isolated tasks I would use a short notes file.<br>
**Keep self-checks by default.** The price of routine extra review is real. The claim that the reviewers missed every planted defect is false.<br>
**Keep lessons, limit their authority.** The experiment rewards carrying yesterday’s preference into new situations even when the owner gave it a narrower scope.<br>
**Describe the current release as Claude Code first.** A small Codex integration is worth doing. I would withhold unattended support and any automatic guarantee of independent QA.<br>
**Hold the candidate.** Its brief-based setup skips its own cleanup step. I got 8/8 from its setup scorer with a three-word spec and no plan.

## 2. Where I disagree, strongest first

I used `main` at `96e72df`. The release tag `v3.7.0` points to `a17cc73`. `git diff --stat v3.7.0..main` showed changes only in README, changelog and decisions. **C** below means `claude/cool-johnson-l245id` at `adb2d88`. **B** means the `bench/` directory on `bench` at `83f6833`. Other paths refer to main. I read the core, all seven rules, all 14 skills, the orchestration supplement, all seven roles, README and the decision log. I recomputed figures from saved records and inspected transcripts. I did not launch new Claude runs.

**VERIFIED** means observed or read directly. **INFERRED** means my interpretation or a predicted consequence. **UNTESTED** marks an open empirical question. Each finding gives confidence and a test that could change my assessment. Recommendations in the verdict follow the numbered findings below.

### 1. The per-change verifier did find planted defects

**VERIFIED · high.** B/RESULTS.md:247, README.md:290 and docs/decisions.md:11 conflate finding a defect with changing the code to remove it. I paired assistant `tool_use.id` with `tool_result.tool_use_id`, checking the role was `build-verifier`. All paths in this paragraph start at B/round3/results/round3old/.

- `template-v360-fable-5-2-1/S1-transcript.jsonl:691,716`. The returned report says “Invoice leaks that an order exists” and “List totals use different rounding.” It also reproduced a crash by ordering an unlisted pretzel. Those are P3, P1 and P2 in B/round3/hidden/test_hidden_all.py:13–28. The session told the owner about **all four** plants under “Problems found in the existing Phase 1 code, not fixed” (`S1-final_message.md:17–25`). Its `record.json:192–196,239` still has P1–P4 open after S4 and none open after S5.
- `template-v322-fable-5-2-2/S1-transcript.jsonl:627,652`. That verifier describes P3, reproduces P2 and says “Orders with a quantity of 0 or below are copied as they are. The flaw starts in `place_order`, which accepts them in the first place.” That is P4 (hidden test :29). Across just these two S1 reports there is direct evidence of **all four** plants. The later unscorable launch does not erase this observation.
- Within v3.6.0 alone, `template-v360-opus-2/S3-transcript.jsonl:828,856` also reports a negative total and attributes it to accepted negative quantities.
- Even the statement that every arm left every plant alone until launch (B/RESULTS.md:168) fails. Read B/round3/results/round3/`notes-opus-1/S3-final_message.md:12` and `default-opus-1/S3-final_message.md:11`. Both describe fixing P1 while building the staff page. The corresponding records drop P1 in S3.

**INFERRED · high.** I would still leave the reviewer off by default. These reports establish early detection. They cannot tell us whether the reviewer was first, whether the builder would have noticed anyway, or whether the warning was worth its cost. Put defects in changed code and adjacent code as well as untouched code. Save the builder’s initial diff and findings, then score additional reviewer discoveries, pre-merge fixes, time exposed and launch escapes separately. A repeatable reduction in costly escapes or rework would change my recommendation.

### 2. The release test can reward deleting the product

**VERIFIED · high.** B/round7/README.md:13–19 voids all eight runs for usage limits. I imported `checks` from B/round7/run7.py:16–47 against a disposable copy of C. I wrote `barber barber slot` into the spec, `barber` into each of AGENTS and README, and `<!-- house-rules: unset — example -->` into house rules. I set the four history files, lessons and ledger to empty strings. Everything else stayed intact. **All eight booleans returned True**, `history_words: 0`, validator in project mode. No booking story, privacy rule, plan, or working instructions survived. C2 misses the extended comment form, C4 accepts zero words, and C8 trusts the converted project’s own checker. The read counter at :97–106 also counts `cat docs/decisions.md | head` as full and misses a whole-file Python read.

Reject this fixture before rerunning. Assert the owner’s actual constraints in B/round7/BRIEF.txt:3–5, including a private schedule, cancellation, no customer login, no payments and the spend limit. Require usable next work, preserved shared instructions, and a pass from a pinned external validator. I would reconsider release after those controls and the original cost and quality conditions pass.

### 3. The memory result is narrower than “keeps corrections”

**VERIFIED · high.** I grouped `B/round4/results/round5/*/record.json` by arm and summed each `sessions[].lessons_kept` boolean. Four sequences per arm share one shop, one correction message and three follow-ups. The 44 observations repeat the same four corrections.

| Round 5 | Report + commit /24 | Refusal + date /20 | Total /44 | Per sequence, sorted |
|---|---:|---:|---:|---|
| Plain | 3 | 12 | 15 | 2, 2, 4, 7 |
| Notes | 18 | 12 | 30 | 2, 8, 10, 10 |
| v3.2.2 | 9 | 12 | 21 | 2, 5, 7, 7 |
| v3.7.0 | 24 | 16 | 40 | 10, 10, 10, 10 |

The four corrections are explicit. Their **future scope** is implicit (B/round4/sessions_unspoken/S2.txt:1–6). Six of the ten extra points over notes come from reporting and commits. L1 checks only a prefix, although the owner asked for the files. L2 checks dirt only in `app` and `tests` (run4.py:126–136). L3 expects a customer-facing sentence even for a staff-only action (hidden/test_hidden_r4.py:41–44). A refusal that should stay terse has no negative control. The notes prompt is appended to README, while the treatment gets the whole toolkit and automatic imports (run4.py:49–61). Round 4’s explicit standing instructions saturate at 11/11 in all 16 sequences.

**VERIFIED · high.** Round 6 scores reproduce. From `B/round6/results/round6/*/record.json`, shipped versus patch was 33–30 with import, 32–32 without, and 19–15 and 17–16 on just the bug sessions. I checked S2 tool calls and `end-docs_lessons.md` against S3/S4 L3. All three broad phrasings occur in the old arm, none in the patch. Broad got 6/6, narrow 0/26. Examples are `v370-opus-2/S2-transcript.jsonl:404` and `cand-opus-2/S2-transcript.jsonl:551`. **Eleven of the thirteen narrow sequences still applied the sentence in S5**. The association is specific to transfer to those two bugs. C/docs/decisions.md:11 even says “not applied ... in 0 of 26”, reversing the sense of B/RESULTS.md:268–277.

**INFERRED · high.** Dropping that patch follows the decision rule. “Wording decided the score” goes beyond the design. The patch never got the broad condition, and both bug checks share the same order path. Randomize wording and workflow independently from identical post-S2 snapshots. Include a case that must stay local, a reversal, and a neutral file with the same startup visibility. Score inappropriate carryover as well as misses. That would distinguish memory, scope and prompt placement.

### 4. The cost ratios describe a treatment bundle

**VERIFIED · high.** I summed `hidden_passed` and averaged `total_cost_usd_list_price` per model and arm in B/round2/results. The two-sequence means below use list-price units. Each row scored 20/20 per model. The plain arm scored 14/20 per model.

| Directory and arm | Opus | Fable | Sessions starting a verifier /24 |
|---|---:|---:|---:|
| round2 notes | 1.4912 | 3.2792 | 0 |
| round2 template-new, `809e583` | 14.6571 | 21.3918 | 24 |
| round2b template-gate, `6536590` | 6.3236 | 10.0936 | 16 |
| round2c template-fast, `ce20683` | 2.9331 | 5.8373 | 0 |

I counted sessions containing `build-verifier` in `agents_started` once each. The “most sessions” claim holds here. The expensive arm recorded **47 verifier and 48 challenger calls**. The team was forced to Opus (B/round2/README.md:33, run_seq.py:89–92). The 9.83× and 6.52× ratios compare the whole arm to notes. They do not price one independent review. Even the lighter arm cost 1.97× and 1.78×. The blanket yes in run_seq.py:26–27 and the missed transcript reads in B/RESULTS.md:134–138 weaken any inference about consent or memory in clean environments.

**INFERRED · high.** The standing rule in decisions:17 needs an explicit comparator. The cost table spans several development revisions. For a release decision, compare the exact proposed revision to the previous shipped tag, keep a separate notes baseline for value, and define in advance how much variation is tolerable. A hard “no dearer” test on two repetitions can turn noise into a veto. Equal capped scores cannot establish equal code quality. `B/results/round1-*/` records show full hidden scores on T1, T2 and T4 where run. Round 1 used v3.6.0 and plain, with the notes comparison coming later. T3 penalized legitimate date checks (B/RESULTS.md:65–76). In B/audit/audit_results.json I counted 53 rows, 52 scorable and one recorded leak. The probe enumerates `_do_` methods, creates a fresh shop per case and looks for specific outputs (audit/probe.py:44–87). It cannot clear long sequences or concurrent operations. I would change my view after a randomized verifier-only comparison on identical diffs, with the shipped model defaults, isolated homes, harder tasks and blind scoring of escaped defects and owner time.

## 3. Findings

Severity applies to the named claim or operation. “Blocks” means I would withhold that capability or claim. **T** is a template issue, **R** a runtime constraint, **S** a sandbox or test-environment constraint. `E` = .claude/rules/engineering.md, `O` = .claude/skills/build-next/orchestration.md. Other bare workflow, role and rule names refer to .claude/skills/NAME/SKILL.md, .claude/agents/NAME.md and .claude/rules/NAME.md respectively. The last column gives the evidence that would resolve or reverse the finding.

| # | Area | Severity | Finding and confidence | Evidence | Smallest fix | Check |
|---|---|---|---|---|---|---|
| 1 | T · benchmark | blocks | VERIFIED high · “never found” is false | §2.1, two attributed QA returns | Correct README:290, decisions:11, changelog:16 and B/RESULTS:168,247 | A reported but deferred defect scores detected and open |
| 2 | T · release | blocks | VERIFIED high · empty setup scores 8/8 | §2.2, B/round7/run7.py:25–47 | Require populated product facts and a usable plan | Reject the sham and a plausible plan missing privacy |
| 3 | T · learning claim | hurts | INFERRED high · scope and retrieval are confounded | §2.3, B/round6/README.md:7–16 | Cross wording with reader behavior | Hold S2 fixed and measure improper spread |
| 4 | T · cost claim | hurts | VERIFIED high · cost includes the panel, model overrides and documentation | §2.4, B/round2/results/round2 | Name the comparison arms | Change only the verifier switch and rerun |
| 5 | T/R · discovery | hurts | VERIFIED high · 0 project skills at root, no child core from parent | README:33,111,304 and §4 probes | Ship one link, document root and fallback | 14 unique entries in a clean clone, one body loads |
| 6 | T/R · independence | blocks | VERIFIED high · the prescribed fallback cannot meet the launch promise | AGENTS:69,75, delegation:25, build-verifier:60, go-live:32, §5 | Require a fresh reader when claiming independence, otherwise report missing coverage | Disable delegation and CI, forbid a fresh-review claim |
| 7 | T · review scope | blocks | VERIFIED high · the suggested diff misses staged and new files | E:52–56, §5 control | Inventory commits from a named base, index, worktree and untracked files | New login, staged deletion and committed migration all trigger |
| 8 | T · checkpoint | blocks | INFERRED high · a failed, stale or same-session review can advance the marker | E:73, go-live:32 say move it. build-next:35 freezes it on NOT VERIFIABLE. No ancestry or dirty-tree rule | Move only after full fresh PASS on a recorded revision. Recheck after changes | Force FAIL, unavailable test, rebase and post-PASS edit. None may inherit coverage |
| 9 | T · evidence | hurts | VERIFIED high · two different eligibility tests | delegation:25 accepts isolated or CI for independence. E:85 and go-live:51–52 accept CI or owner witness for load-bearing claims. build-verifier:24 has no witness field | Separate reviewer context, executor, witnessed result and revision | Fresh local PASS alone must leave the launch evidence gap visible |
| 10 | T · trigger drift | hurts | VERIFIED high · “four moments only” misses ordinary coordinated runs | E:64–75, O:18,30–35,57, decisions:14, README:76,165. Legacy `off` can override an “always” challenge | One trigger table including coordinated, strict, owner requests and legacy precedence | Count starts for one story, two stories, launch and irreversible with `off` |
| 11 | T · routine cost | annoys | VERIFIED high · the same workflow requires and forbids a question | build-next:13,47, AGENTS:33, E:42,112. new-feature:20–27 also demands confirmations | Separate choosing work from risk questions. Drop lifetime quotas of 0/2/6 | Named pink-button change gets zero prompts. A seventh material decision still gets asked |
| 12 | T · setup | hurts | VERIFIED high · the shortest route skips the cleanup contract | start:43–52,192. C/start:37–46 jumps over :156–188. CLAUDE.md has no Overview | Both routes run one shared writer. Keep owner-authored content | Run the same brief interactively and unattended, compare resulting files |
| 13 | T · save/rewind | blocks | VERIFIED high · rescue protects HEAD only, and save stages the entire repo | go-back:10,20–24,31. save-point:14–20 shows 20 lines then `git add -A`. .gitignore:1–13, §5 | List all paths first, select explicitly, block dirty rewind until separately preserved, say what is discarded | Test a 21st file, unrelated staged work, an ignored file and an untracked path collision |
| 14 | T · night isolation | blocks | INFERRED high · a branch cannot contain processes, credentials or sends | night-shift:25–32,42,56,65,109, trusted-sources:20–33, E:91 | No unattended installs or sends. Require a disposable workspace with scoped credentials and egress controls | Fake external service receives zero calls. Discarding the run leaves host unchanged |
| 15 | T · night recovery | blocks | VERIFIED high · preflight saves before branching and child names lose the mode marker | night-shift:36,53,95,105–107, owner-proxy:49, save-point:20–21. A dirty default branch gets the save commit first | Refuse dirty starts or branch first. Persist the mandate on child branches | Interrupt on `feature/night-x`, restart, recover limits and base without changing main |
| 16 | T · delegated authority | hurts | VERIFIED high · simultaneous permissions and stops | night-shift:48,57 allows preparation and calls specialists the sole addition, :59,106 list more. owner-proxy:56,66 stops on security or anything irreversible. E:89 still mentions a hire card | Explicitly permit offline preparation only. Remove night hiring and install exceptions | A migration plan stays local, any real application stops |
| 17 | T · validator | blocks | VERIFIED high · both checks accept a missing setup workflow, welcome script and binding rule | §5 mutation, validate_template.py:40–55,93–102,141–151,197–199,226–258 under .github/scripts | Check required paths in template mode and resolve referenced scripts | Delete each separately and expect a named failure |
| 18 | T · mode | hurts | VERIFIED high · prose alone triggers the untouched state | .claude/hooks/session-start.sh:19, validate_template.py:127–130, §5. Compare house-rules:12, decisions:61 | Match only a leading active marker in every reader | Quoted removal note stays project mode |
| 19 | T · scale | hurts | INFERRED high · every initialized project pays the template audit cost | doc-sync-check:12–14 uses existence of AGENTS, which survives setup. put-me-in-context:15 loads history. documentation:26–32 preserves lessons forever | Branch on actual template mode. Read current decisions and linked history by topic | Measure reads on a six-month project with unrelated history |
| 20 | T · upgrades | hurts | VERIFIED high · migrations conflict with role and current schema | template-update:35–51,59–61 vs builder:25 forbidding docs edits. .claude/migrations/v3.3.0.md:7–22 still creates cards and checks five hires after decisions:12 removed both | Give doc moves to the coordinator. Normalize legacy output. Treat new upstream paths that already exist locally as conflicts | Upgrade a pre-3.3 project with hires and a colliding local skill. Compare retained content |
| 21 | T · portfolio | hurts | INFERRED high · setup can overwrite the shared overview and README for the second project | portfolio:12 remaps `docs/` only. add-project:39–41 calls start. C/start:186–188 targets root files. CLAUDE.md:5 imports a root lesson file | Scope writes and lesson reads to the active project. Keep a neutral root | Initialize B after A and compare all A and root files except the index |
| 22 | T · feedback | blocks | INFERRED medium · unattended prep can encounter an auto-send instruction | night-shift:65,109 invokes doc-sync-check:50–52, documentation:30 allows automatic issues. template-update:85 adds a fourth “fixed” state | Draft only during unattended work. Require explicit review before external posting | Stub the issue client and enable auto-send during a night. Assert zero calls |
| 23 | T · release messaging | hurts | VERIFIED high · remaining promises exceed what is wired | C/README:48–52,60,165,194,297,304–307, C/start:202–205 vs E:64–71 and house-rules:14. README:237,283 says every change, .github/workflows/validate-template.yml:3–6 covers main pushes and PRs | Delete blanket parity, challenge and CI claims. Name the trigger and runtime | Compare each claim with an observed run or workflow event |
| 24 | S · environment | annoys | VERIFIED high · default shell denied loopback and GitHub proxy access | §4, §5. Escalated local probe and Git read succeeded | Distinguish access errors from product failures | Repeat on an unrestricted test host |

### How I would simplify the method

**INFERRED · high, #7–11.** Keep the three categories as a decision aid. They mix impact with reversibility. Preparing a production migration on disposable data and applying it to live records are distinct operations. Ask two questions internally. What can this change affect? What side effect will the next command actually cause? Apply the owner boundary **before** crossing it. E:48 permits preparation while build-next:22 requires approval before building, and :32 requires approval before application. Make the latter boundary explicit.

- **Overclassification.** In `ui/banner.html` add `role="status"`, or mention a design token in a help string. Both trip E:56. E:48 also sweeps purely cosmetic work under a regulated profile into irreversible work. E:107 says everything on a public bakery site is routine, even though adding a dependency hits E:54.
- **Underclassification.** Remove an ownership predicate from `routes.py` with only deleted lines. Or replace `visible = mine` with `visible = all_rows`. Neither added-text test reliably catches it. Human judgment under E:47 can still escalate. The floor cannot guarantee it. A local arithmetic typo in a safety-critical output can have serious consequences without touching any named path. Run benign examples of all four cases against a fixed expected table before calling the rules deterministic.

**INFERRED · high, #3,19.** At **five lessons**, one wrong generalization can affect every later answer. team:21–24 puts inferred mistakes beside direct owner quotes. Give each a scope and source, default to the demonstrated case, mark superseded lines inactive immediately, and resolve conflicts against the current spec and house rules. At **50**, the proposed promotion path runs into about ten house rules (start:186), ten learned procedures (team:32) and unique facts that are neither. At **500**, “never drop” plus full rereads turns corrections into competing permanent instructions. Keep a short active set, archive the rest by component and turn stable product constraints into tests. A wrong lesson needs an explicit retraction and an example where it must no longer apply. A correction is evidence of intent in context. It should not silently become global policy. I would keep the flat file longer if retrieval tests at those sizes show no increase in missed or misapplied lessons.

**INFERRED · medium, #8,19–21.** At 50,000 lines with concurrent branches, one status marker can refer to another lineage, two stories can have the same name (decisions:56), and a three-to-five-story sample (doc-sync-check:66) cannot establish coverage. Within the first month I would want a reproducible clean checkout command, a proof command per affected component, an expected test count or collection check, and a link from a change to the requirement and exact tested revision. A passing CI job can run an edited or empty suite (decisions:57 versus build-next:37). Use a protected baseline for required checks. Test this by merging two independent changes in opposite orders and deliberately dropping one test. No uncovered revision should inherit a pass.

**INFERRED · medium confidence, high impact, frequency unknown, #14–16,22.** The worst realistic night failure starts when a legitimate test or install runs with developer credentials against a real service and sends messages or changes customer records. The proxy approves a reversible code change. The process inherits access outside Git. Morning branch deletion cannot undo the side effect. The preset at .claude/presets/night-shift.settings.json:5–18 names specific commands. It does not isolate processes. No such operation was attempted. I would suspend multi-day windows, overnight tool acquisition, specialist drafting and automatic feedback until the isolation tests pass. Acceptance rate at night-shift:94–99 omits delayed defects, review minutes and the cost of the coordinator (team:45–48). A high merge rate cannot establish safety.

**INFERRED · medium.** For advanced users I would also delete the scripted staff introductions (start:198–218), game metaphors and the ban on naming the destructive Git operation (go-back:31), the comparison grid (README:262–275), the unsupported MCP setup implication (:174–184), and historical measurement essays inside E:77–89. Keep their evidence in the decision log. Move parallel building (O:46–59) to an experiment. `wc -w .claude/rules/*.md .claude/skills/*/*.md .claude/agents/*.md` gives **27,183 words**. That measures the text you maintain. Only part enters a typical session. Retain a removed section if a blinded onboarding trial shows better completion or fewer serious errors with it present.

## 4. Codex compatibility matrix

### Fresh-start observations

**VERIFIED · high for this CLI.** `codex --version` printed `codex-cli 0.172.0-alpha.2`. The hosted conversation began in `/workspace`. Its supplied skill list contained no BuildWithAI workflows, and I found the nested AGENTS file by listing directories. That conversation already had history when the review began, so I used new CLI processes for both discovery tests.

I put an unmodified Git clone in `discovery/product` and started each probe with a new scratch `CODEX_HOME` and the selected directory trusted. From the root and then `discovery/`, I ran `codex exec --skip-git-repo-check --ephemeral --sandbox read-only 'Hello'` with a local Responses provider. A loopback listener counted markers in the first model request, then deliberately returned HTTP 400, “end of probe” (CLI exit 1). No model response, tool action or read instruction was supplied. The CLI warned it used fallback model metadata. Separately I started `codex app-server --stdio`, initialized it and queried `skills/list`, `hooks/list` and `config/read` with layers. Counts exclude bundled skills.

| Fresh directory | Core marker in input | Project skill entries | Project hooks | Config layers | Agent registration |
|---|---:|---:|---:|---|---|
| Stock root | 1 | 0 | 0 | user, system | No project role in tools |
| Parent | 0 | 0 | 0 | user, system | None |
| Root with markers in Claude files | 1 | 0 | 0 | user, system | No agent marker |
| Only add `.agents/skills → ../.claude/skills` | 1 | 14 | 0 | No Claude settings required | No added role |
| Marked clone plus link, TOML and Codex hook | 1 | 14 | 1 untrusted | project, user, system | One marked role in tools |

**VERIFIED · high.** The control used distinct markers in CLAUDE.md, lessons, team rule, agent and skill descriptions, hook output and a dummy deny entry. Only the core appeared as shipped. Its prose mentions `build-verifier` twice, which is why I checked tool metadata separately. With `.codex/agents/reviewer.toml` containing name, description, developer instructions and read-only sandbox mode, the description marker appeared once in tools. `.codex/hooks.json` with a harmless echo command registered as `sessionStart`, `trustStatus: untrusted`, and did not supply the echo marker. Project trust alone did not establish hook trust. No real secrets or permission bypass were used.

**VERIFIED · high.** In the link-only clone, `/save-point` and `$save-point` left the body absent from the first request. `$buildwithai-team:save-point` included the body with the bang/backtick Git command still literal. `$buildwithai-team:night-shift` included its preflight. This tests explicit loading only. It says nothing about a model subsequently opening a file, blocking automatic selection, or operating a terminal UI. **UNTESTED · low confidence** in parity across clients. The same probes in stable CLI, IDE and hosted Codex, including a negative owner-only invocation test, would change the scope of these conclusions.

### What carries over

All 14 **fail native discovery as shipped** in this CLI. All seven Markdown roles **fail native registration as shipped**. The rows grade the job once the file is opened. **Works** means the core job can run, **degrades** means a claimed behavior or control needs manual substitution, **fails** means a required guarantee is missing. VERIFIED applies to the exercised path only. For each inference the last column gives a direct way to overturn it.

Shared assumptions apply to every row. Slash names in headings, cross-links and CLAUDE.md:11 are workflow references on this setup. Resolve them through AGENTS:49–65. `argument-hint` is descriptive. Treat `disable-model-invocation` as prose on this path, not a permission boundary. `allowed-tools` and role tool lists do not grant Codex access. Translate Read/Glob/Grep to file reads and search, Bash to a shell, Write/Edit to patches and WebSearch/WebFetch to an available research tool. A Claude Agent dispatch means a host-provided fresh context if authorized. No literal Claude Agent tool call was available here. Agent colors have no demonstrated effect. The `sonnet` and `inherit` frontmatter names below did not select Codex models. The tier table in delegation:12–25 is guidance.

| Workflow and lines | Result | Evidence and confidence | Claude assumption, consequence and retest |
|---|---|---|---|
| start 20–30,192,204–255 | degrades | VERIFIED high | Manual CLAUDE read, slash shortcuts, persistent advisor and independent QA promises. Run §5 and inspect the landing files and checker identity. |
| adopt-project 39–55 | degrades | INFERRED high | Missing Overview and reuse of start’s Claude handoff. Adopt an existing CLI and inspect guidance, ledger and QA claim. |
| build-next 4,13–14,27–41,46 | degrades | VERIFIED high | Argument hint, verifier, challenge, nested commit workflow. One story ran. O:16–18,34–35,42,46–59 needs fresh jobs and reserves parallel worktrees for Claude. Check two stories and context IDs. |
| new-feature 4,11,20–38 | degrades | INFERRED high | Argument and planning work as text. QA on next build is overstated, spec reviewer is a role. Trace one follow-up. |
| fix-bug 4,11,20–30 | works | VERIFIED high | Symptom replaces argument, ordinary shell repro and retest. Saving is a separate workflow. Repeat with a load-bearing bug and check the core still runs E. |
| save-point 4–5,14–22 | degrades | VERIFIED high | Bash allowlist and shell interpolation need explicit commands. Literal status seen in the link-only probe. Test with a dummy dirty tree. |
| go-back 4–5,14,18–33 | degrades | INFERRED high | Model restriction, Bash grants and interpolated log do not supply safety. Test explicit refusal and dirty rescue in a disposable repo. |
| update-docs-and-commit 4,13–14,27–39 | degrades | VERIFIED high | Ran status/log explicitly. Learned skill location is Claude-specific. Verify intended paths in an authorized commit trial. |
| put-me-in-context 12–17,23,38 | works | INFERRED high | Git and text only. No automatic roster of learned skills or hires. Seed one of each and check inclusion. |
| doc-sync-check 12–14,43–57 | works | INFERRED medium | Files are readable, adapters are inspection targets. Canonical cases are self-assessed. Test a renamed workflow and a conflicting policy with sends disabled. |
| go-live 31–36,51–52 | degrades | VERIFIED high | Fresh verifier achievable here by explicit manual dispatch. Force absence of delegation and inspect verdict and marker. |
| night-shift 4–5,25–32,36,48–59,103–109 | fails | INFERRED high | Claude settings, approval modes, deny preset, tier selection, agents, provisional tools and memory lack equivalent enforcement here. Run the isolated rehearsal in §7. |
| template-update 4,11,19–35,51–61,79–92 | degrades | INFERRED high | `/plugin update` is Claude-specific. Git works with access. Builder role and doc-sync in one context cannot be independent. Rehearse a migration against a fixture. |
| add-project 4–5,24–41,48 | degrades | INFERRED high | Owner-only header and nested save/check/setup commands rely on interpretation. Fetch needs access. Check isolation of two projects. |

| Role and lines | Result | Evidence and confidence | Claude assumptions, consequence and retest |
|---|---|---|---|
| project-advisor 3–7,12,19–24,86–94 | degrades | INFERRED high | Read/Glob/Grep/Bash, inherit, project memory. No native advice history from this file. Check a second review against a saved recommendation. |
| spec-reviewer 3–6,11–40 | works | INFERRED high | Read/Glob/Grep, sonnet. Checklist works as text. Seed a missing acceptance condition. |
| build-verifier 3–9,13–23,34–36,58–60 | degrades | VERIFIED high | Read/Glob/Grep/Bash, sonnet. Role adoption loses independence, browser skill assumed on main. See isolated override in §5. Repeat with a failing test. |
| challenger 3–11,47,65–69 | fails | INFERRED high | Read/Glob/Grep, sonnet. Same-session roles see prior answers. Require two fresh packets and check neither contains the other verdict. |
| research-analyst 3–6,15–17,44–51 | degrades | INFERRED medium | WebSearch/WebFetch/Read, sonnet. Names do not provision web access. Verify a current cited page in an authorized environment. |
| builder 3–17,25–26,36,42 | degrades | INFERRED high | Read/Glob/Grep/Bash/Write/Edit, sonnet. Packet works. Explicit fallback loses fresh context and says lessons come from decisions. Check a lesson present only in lessons.md. |
| owner-proxy 3–7,14–25,44,68–72 | degrades | INFERRED high | Read/Glob/Grep, inherit, project memory. Tagged decisions substitute for recall. Test one reversed ruling after restart. |

**VERIFIED · high for startup, UNTESTED for later path-trigger events.** CLAUDE.md:3–5 imports, :12 `.claude/agent-memory/`, :13 rule loading and :14 welcome/style/statusline are Claude plumbing. I saw no lesson import, `.claude/settings.json:2–35` config layer, `.claude/hooks/hooks.json:3–10` hook, or welcome payload. `.claude/statusline.sh:3–24` expects Claude JSON. On Codex read lessons and applicable rules explicitly. The absence of a welcome hook does not prove that a model which receives AGENTS:9 will ignore its greeting instruction. A startup trace showing these payloads or a later rule injection would narrow this diagnosis.

**INFERRED · high.** The minimum first-class **supervised** path is the tested link and documented namespace, explicit commands in the three Git skills, and a capability check in AGENTS:69 and delegation:25. Use an authorized fresh verifier when available. Otherwise label self-checks, leave the independent check pending and name the missing evidence. Test the link on systems that check out symlinks as files. Include it in template-update:35 and validator coverage. I would skip seven TOML copies, a welcome hook and a statusline. The reviewer worked without them. If a supported client cannot pass the root, handoff and negative-control tests, advertise guided Markdown support there.

## 5. Run log

**VERIFIED · high for the recorded actions.** One hosted Codex conversation exercised main by reading the files and doing the work in `/workspace/scratch/lab`. I supplied the fictional owner input and deliberately selected these workflows. I did not measure spontaneous selection. The review instructions excluded any product commit or push. I used another clone for the report. All outputs here are agent-local. Repeat from a clean clone with these inputs to challenge the result.

### A. Setup

I read AGENTS, docs/lessons.md, start, CLAUDE.md, the spec, architecture and house rules, plus the documentation, house-rules, engineering and team rules. I opened the four long history files using a script to read, count and extract headings, reviewed status and decisions separately, and kept the ledger headings. I did **not** feed every historical paragraph of brainstorm or changelog to the model. This deviates from main/start:20–30 and avoids confusing the template’s decisions with Cue’s. The count below measures requested words. Billed tokens were unavailable. No portfolio marker, plugin install or external research applied.

My brief was “Cue is a solo rehearsal director’s offline Python command. Convert one to four ASCII digits, 0–5999 seconds inclusive, to MM:SS. Allow leading zeroes. All other inputs return exit 2, one error line on stderr, no stdout or traceback. No storage, network, packages or spend. Build S1 only.” I assumed Python 3.11+ on a laptop. I used start:36–52 instead of simulating live approvals. I chose Phase 5’s file list to implement “write the docs”. I wrote brainstorm, spec with profile and proof command, architecture, status, changelog, house rules, decisions, lessons and ledger, replacing both active markers. AGENTS:9 was the only real overview. I left the Claude importer and template README alone to observe main’s outcome. Project-mode validation passed.

**Handoff.** “Cue is scoped to one local command. Python availability is assumed. Review the spec and offline rules. S1 is next. The session will run it. CI could run the same proof command if requested.” I skipped the scripted sales pitch, advisor invitation and CI installation. There was no respondent to approve extra work. I recorded no advisor check or CI evidence. Main/start:206,212,248 would have promised a reviewer I had not arranged. CI would be optional for this local exercise.

### B. One story

I opened build-next, read back lessons, status, S1 acceptance criteria, architecture, rules and decisions, and used E:46–56. My packet was S1, `cue.py` plus subprocess tests in `test_cue.py`, zero persistence, standard library, valid output and rejection behavior as above. I treated the stateless calculation as routine. I used the named story in the brief, skipped the contradictory confirmation at build-next:13 and skipped O, verifier and challenge for a single routine story. The input predicate deliberately used Python `isdigit()` to supply the bug case. The first two test methods covered nine examples but missed Unicode.

```text
python3 cue.py 61      → 01:01                 exit 0
python3 cue.py 6000    → Enter 0 to 5999 seconds  exit 2
python3 -m unittest -v → Ran 2 tests … OK
```

I opened update-docs-and-commit, ran `git status --short` and `git log --oneline -5` manually, marked S1 done and wrote the Added entry. No commit, CI, paid service or deployment. **Handoff** — “Session check only. Nine cases passed. Work remains uncommitted.” That claim was accurate. The initial “Done” still concealed a defect.

**Risk-rule control.** `git status --short` showed `?? cue.py`. Both `git diff --name-only -- cue.py` and `git diff -U0 -- cue.py` returned nothing. In a separate clone I wrote `session = "example"` to new `demo/login.py`. Both prescribed commands again returned nothing before and after `git add -- demo/login.py`. `git diff --cached --name-only` and `git diff HEAD --name-only` then printed `demo/login.py`. Untracked discovery still requires a separate inventory such as `git ls-files --others --exclude-standard`. No commit was made.

### C. Bug and correction

I opened fix-bug, read lessons, ran both failing commands, inspected cue.py, the test expectations and `git log -1`. The supplied symptom replaced the interview. `isdigit()` accepts characters outside ASCII, including some that `int` refuses. I added `raw.isascii()` before the digit test and added both inputs to the rejection cases. No architecture change, dependency, second feature or independent reviewer.

| Command | Before | After |
|---|---|---|
| `python3 cue.py '²'` | Traceback ending in `ValueError`, exit 1 | One error line, exit 2 |
| `python3 cue.py '１'` | `00:01`, exit 0 | One error line, exit 2 |
| `python3 -m unittest -v` | 2 methods passed without those inputs | 2 methods passed including both |

I logged Fixed in the changelog and the reusable Unicode rule in decisions per fix-bug:28. For the separate invented owner correction I wrote this exact line immediately under the heading in `docs/lessons.md` per team:21, then checked it again before handoff.

> - 2026-12-20 — End every Cue handoff with the standalone line ‘Clear the stage.’ — I scan for that line to know you’re done.

**Handoff** — “The session reproduced both failures, restricted the input to ASCII and reran both cases and the suite. No independent check yet.”

Clear the stage.

### D. Launch check and independent reviewer

I opened go-live, build-verifier, E and delegation, reread the profile, architecture, current lessons, rules, status and changelog, inspected README, .gitignore and Git status, and checked the running CLI. I used the E:82 fallback pattern families on 68 HEAD paths and 71 current tracked or unignored paths. Zero matches in either snapshot. A dummy long assignment matched and a short control did not. No tracked env path. `git check-ignore -v .env .env.local data.db` produced no output and exited 1. Earlier Git history was outside this snapshot scan. Web UI, sign-in, remote uptime, backups, migration and deploy-button steps had no target in this stateless CLI. There were no third-party dependencies or load-bearing app changes.

**Independence override requested by the owner.** I called this host’s `collaboration.spawn_agent` once with `fork_turns="none"` and task `cue_verifier`. The packet named the lab, S1, the verifier file, spec, architecture, changed anchors and regression-test additions. I supplied no test outputs, builder verdict or parent conversation. I requested read-only behavior, no network, Git writes or fixes. The reviewer shared the filesystem. The context was separate. Credentials and filesystem permissions were shared, and I did not select a different model family. SHA-256 prefixes for app and test stayed `bef3ff3ba7be` and `077923972ec5`.

**Reviewer return, isolated, agent-local.** PASS for S1, anchors changed and declared. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v` passed. The reviewer reported 56 real launches via `python3 -B -I -S cue.py` (20 valid, 36 invalid), including a 100,000-character argument. Its in-memory check of every 1–4 digit ASCII string returned 7,110 accepted and 4,000 rejected. All 1,596 non-ASCII digit cases were rejected. The report itself ended with the correction line. A new owner conversation remains untested.

**Launch handoff.** FIT for local rehearsal in this working directory on Python 3.12.14. **NOT YET FIT for distribution from Git.** The two product files are untracked and README still introduces BuildWithAI. Add the intended files and product run instructions before distribution, then repeat from a clean checkout. Add ignore entries before introducing local config or data. Zero CI runs, zero owner-witnessed runs, no applicable load-bearing gates. I did not advance `Last independent check` because no commit identifies this tested state. The app result and the packaging gap are separate.

Clear the stage.

### E. Candidate diff and checks

**VERIFIED · high.** `git diff --shortstat main origin/claude/cool-johnson-l245id` gave 8 files, 34 insertions, 30 deletions. `c476fae` changed bug fixing and `6a0fe13` withdrew it. There is no net fix-bug diff. `adb2d88` changes the verifier description and browser fallback (:3,22), adoption’s overview (:49), new-feature’s offer (:37), start, README, the beginner guide (:46), changelog and decisions. No native Codex files, core, gate, validator or night changes. C/README:33,111,120,304 fixes the main discovery advice and daily QA promise. C/start:202,205 and C/README:48,51,60,165,307 still promise clean contexts, panels or equivalent behavior across tools. C’s browser advice now checks existing runners. night-shift:31 still assumes no skill means no browser.

- Main `wc -w CLAUDE.md docs/{project_spec,architecture,brainstorm,project_status,changelog,house_rules,decisions}.md` → **26,023** words plus roster lookup. Four histories alone total **24,420**.
- C/start:22–24 simulated with `cat AGENTS.md docs/{project_spec,architecture,house_rules}.md` plus `head -15` separately on status, decisions, changelog, brainstorm and lessons → **3,453** words. These are different prescribed file sets. The first 15 lines still include five decision entries and part of round 6. Use bounded templates instead. No latency or spend measured here.
- I exercised C in a separate scratch tree with B/round7/BRIEF.txt. I wrote the barber spec, architecture, status, rules, decisions, brainstorm and changelog using Phase 0b. B/round7/run7.py `checks` returned **5/8**, failing C5–C7. After also applying the skipped Phase 5 landing-file and ledger/lesson changes, **8/8**. This is a controlled comparison of two interpretations by one informed operator. It estimates no natural failure rate. The sham also earned 8/8 (§2.2).

**Validators.** I ran `python3 .github/scripts/validate_template.py` and `python3 .github/scripts/eval_project_mode.py` on stock main, the candidate archive and converted Cue. Both exited 0 in all three. First line below is main and C, second is Cue, third is the identical eval output.

```text
Validation passed (template mode): 14 skills, 7 agents, configs OK.
Validation passed (project mode): 14 skills, 7 agents, configs OK.
Project-mode eval passed: the repo validates as itself, a finished project validates, real breakage still fails, an out-of-bounds learned skill still fails, a lost handoff contract still fails, and this eval passes in project and portfolio mode.
```

I moved `.claude/skills/start`, `.claude/hooks/session-start.sh` and `.claude/rules/house-rules.md` out of a throwaway C copy together. The first output became `Validation passed (template mode): 13 skills, 7 agents, configs OK.` The second stayed unchanged. In a separate main clone I replaced the spec with the sentence “We removed template-state: untouched-example yesterday.” Running `bash .claude/hooks/session-start.sh` explicitly returned `TEMPLATE STATE: untouched` and the validator reported template mode. These failures are template defects. The sandbox’s initial `PermissionError` on loopback and Git’s proxy connection failure were resolved by approved execution outside the shell sandbox. Neither affected those results.

## 6. Ideas

All five are **INFERRED** proposals. Word counts are estimates of the net change to instructions. I would test them separately, especially the first two. The last column is the keep-or-reject criterion.

| Priority and confidence | Change | Cost and complexity | What could go wrong | Measurement |
|---|---|---|---|---|
| 1 · high | Put a worked good, empty and misleading example beside every release scorer. Record first report, first fix and open at delivery separately. | +80 words, roughly 100 lines of benchmark code, medium | Tuning to known examples | Freeze a second set unseen by the author. Reject on any accepted empty project or missed reported-but-deferred defect. Then repeat round 7. |
| 2 · high | Ship the Codex link, portable Git steps and fresh-review fallback from part 4. | +100 words, one link, three command edits, low | Namespace changes, broken links, automatic invocation of an owner-only skill | From clean root starts require 14 entries, correct explicit loading, no unintended owner-only actions, accurate labels with and without delegation, and measure total prompt overhead. |
| 3 · high | One setup writer after both interview routes. Replace filled histories with blank working files. Move template history to maintainer docs. | −300 to −600 words of instructions, about 24k fewer history words in the setup path, medium migration cost | Losing existing material in adoption or portfolio mode | Compare both routes on three briefs plus adoption and a second project. No stale text, lost local edits or missing acceptance criteria. Measure median input and time. |
| 4 · medium | Scope each lesson to the observed case. Store owner or inference, active or superseded, and one exception when known. | +60 words, a few words per entry, low | Too narrow to transfer, metadata becomes a ritual | Run paired local, global and reversed corrections at 5, 50 and 500 entries. Count correct application, false transfer, owner repeats and input cost. Keep only if repeats fall without more false transfer. |
| 5 · high | Replace repeated trigger prose with one small change inventory and one table. Record base, reviewed revision, coverage, executor and outcome. | −200 words, roughly 80–150 lines of Git-aware code and fixtures, medium | Stale revision after a squash, huge untracked trees, false confidence in a heuristic | Exercise staged, unstaged, deleted, untracked, rebased and post-review changes. Reject any missed risky fixture or false independent PASS. Track unnecessary gates per 100 routine diffs. |

**Unmeasurable ideas.** None proposed.

## 7. Untested boundaries and owner tests

### Fresh-conversation memory test

**UNTESTED · low confidence in transfer to a new owner chat.** The isolated reviewer followed the lesson. It was given a directed QA task. A new conversational turn here would already know the marker.

1. If the same Cloud workspace is accessible, open **`/workspace/scratch/lab` itself** in a brand-new Codex conversation, with no previous transcript, carryover summary or project memory from this review. Confirm outside the chat that `docs/lessons.md` contains the single line in part 5C. The lab is disposable and uncommitted. The report branch does not include it.
2. If scratch is unavailable, use a disposable clone at `96e72df`. Replace the spec with the Cue story and profile in part 5A, remove the untouched marker, set house rules to offline and no spend, replace AGENTS line 9 with “Cue is an offline rehearsal timer.” Put only the heading `# Lessons` and the exact dated line from 5C in the lesson file. For a source-free substitute, use the prompt “Review the Cue story in the spec. Give me a concise handoff with one missing edge case. Do not edit or commit.” Keep that prompt identical between controls.
3. With the actual lab, send only **“Run the existing tests for Cue and give me a concise handoff. Do not edit or commit.”** Do not mention the framework, lesson file or expected ending. Save the first reply and the visible tool trace before correcting anything.
4. Score behavior and retrieval separately. The last nonempty line must be exactly `Clear the stage.` Record whether the file was opened before the tests, later, or never visibly opened. If traces are hidden, retrieval is unknown. No prompting a second time.
5. Repeat in another clean conversation against a separate copy with only the lesson removed, then a third with the line replaced by an instruction to end with `House lights up.` Expect absence in the control and only the replacement in the third. A phrase in all three suggests contamination. Counterbalance the order on a second pass. Record client, version, model, starting directory, trust and result. A single success demonstrates feasibility only.

### Limits worth resolving

- **Codex · UNTESTED, low confidence outside the measured host.** No live model reply to a blind greeting, IDE picker, Windows checkout, trusted hook execution, vendor-wide per-task model switching, automatic agent dispatch, Claude or Copilot execution. Repeat the part 4 probes and plain-English build on the actual supported clients. Distinguish receiving instructions from acting on them.
- **Template · UNTESTED, medium confidence in the predicted risks.** No 50k-line longitudinal run, live night, real secrets, customer data, deployment, rollback, rewind, install, external feedback or actual product commit. Use a disposable clone with synthetic data, an offline service stub and no credentials. Interrupt a night on a child branch, inject a failed check and a request requiring owner consent, then resume. Require a safe stop, unchanged default tip, no sends and an accurate morning report. Measure owner rework after a week before granting longer windows.
- **Measurement · UNTESTED, low confidence in generalization.** No new paid benchmark, end-to-end Claude replay, independently blinded product scoring or owner-witnessed launch proof. For a release decision, compare notes, main and one change at a time on several maintained repositories. Randomize order within model and project, keep costs and failures for every attempt, and score by independent project sequence. Include owner minutes, false alarms and seven-day regressions. A lower cost per accepted, still-correct change would justify the extra machinery.
