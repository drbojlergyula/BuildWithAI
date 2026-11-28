# Vendor harness features: what AI coding agent products ship natively, and what users praise and complain about (state as of 28 Nov 2026)

Reading conventions used throughout:

- **[P]** = verified by me on a primary source (vendor docs, vendor changelog, the project's own repo) on 28 Nov 2026.
- **[S]** = secondary source only (blog, tracker, review site, search-result summary). Treat as a pointer, not as fact.
- **[V]** = vendor marketing claim (a number or benefit the vendor states about itself, not independently checked).
- **[U]** = user report (forum post, individual anecdote).
- Dates are given where the source shows one. Where a doc page is undated, I give the version number the page itself cites.

---

## 1. What has Claude Code shipped in 2026 for multi-agent work, and what are the limits?

### Takeaway
Claude Code now ships, natively, nearly every orchestration primitive a third-party "AI team" template used to hand-build: custom subagents with per-agent model, effort, persistent memory, worktree isolation and nesting; script-driven "dynamic workflows" that fan out to as many as 1,000 agents per run; cloud scheduled tasks; a `/goal` keep-working loop; plugins with marketplaces; native AGENTS.md reading; and auto memory. The one piece still flagged experimental is "agent teams" (peer sessions that message each other), and the cloud scheduler is still labelled research preview.

### Cited Findings

**Release cadence**
- Latest version visible on the official changelog is **2.1.332, dated 25 Nov 2026**; five releases shipped between 19 and 25 Nov 2026 (2.1.328 to 2.1.332). [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)

**Subagents (per-agent model, effort, memory, isolation, nesting)**
- Supported subagent frontmatter fields now include `model` (values `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit`), `effort` (`low`, `medium`, `high`, `xhigh`, `max`), `memory` (`user`, `project`, `local`), `isolation: worktree`, `background`, `maxTurns`, `skills` (preloaded in full), `hooks`, `mcpServers`, `permissionMode`, `autoCompactWindow` (needs v2.1.296+), `omitClaudeMd`, and `initialPrompt`. Only `name` and `description` are required; unrecognized fields are ignored silently. [P] — [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- Nested subagents are on by default: "a subagent can spawn subagents of its own, up to three layers below the main conversation." The depth is set with `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` (1 turns nesting off). [P] — [Create custom subagents](https://code.claude.com/docs/en/sub-agents). A third-party site says "up to five levels deep", which conflicts with the official page; prefer the official three. [S] — [AgentPatterns.ai](https://agentpatterns.ai/tools/claude/agent-teams/)
- Per-subagent persistent memory is native: the `memory` field gives a subagent "a persistent directory that survives across conversations", stored at `~/.claude/agent-memory/<name>/` (user), `.claude/agent-memory/<name>/` (project) or `.claude/agent-memory-local/<name>/` (local). The first 200 lines or 25KB of its `MEMORY.md` load into the subagent's prompt. It has no effect if auto memory is turned off. [P] — [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- Several subagent fields are **ignored for plugin subagents**: `permissionMode`, `mcpServers`, `hooks`, `initialPrompt`. This matters for anyone shipping agents inside a plugin. [P] — [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- Recent fixes show per-agent model and effort are actively maintained: 2.1.329 (19 Nov 2026) "Fixed the Agent tool's `effort` parameter being ignored for named teammates in agent teams"; 2.1.330 (20 Nov 2026) changed subagent model fallback to carry over to forks and children. [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)

**Agent teams (still experimental)**
- "Agent teams are experimental and disabled by default", enabled with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. One lead session coordinates; teammates are full independent sessions with a shared task list and a file-based mailbox. [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Listed limitations: no session resumption for in-process teammates; task status can lag; slow shutdown; one team per session; no nested teams; no background subagents from in-process teammates; the lead is fixed; no per-teammate permission mode at spawn; split panes need tmux or iTerm2. [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Teammates do **not** spawn in non-interactive mode (`claude -p`, Agent SDK): a named subagent there runs as an ordinary subagent. So agent teams cannot be the engine of an unattended run. [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Per-teammate model selection exists (spawn prompt, then the subagent definition's `model`, then `CLAUDE_CODE_SUBAGENT_MODEL`, then the lead's model). A teammate's `skills` frontmatter is not applied in either display mode. [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Quality-gate hooks specific to teams: `TeammateIdle`, `TaskCreated`, `TaskCompleted`; exit code 2 blocks and sends feedback. [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Vendor's own cost guidance: teams "use significantly more tokens than a single session"; "Start with 3-5 teammates"; "Letting a team run unattended for too long increases the risk of wasted effort." [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- The changelog lists removal of the `TeamCreate` and `TeamDelete` tools from agent teams (date not captured). [S, from a search summary of the official changelog] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)

**Dynamic workflows (script-driven orchestration)**
- A dynamic workflow is "a JavaScript script that orchestrates many subagents at once. Claude writes the script for the task you describe, and a runtime executes it in the background while your session stays responsive." Available "on all paid plans, with Anthropic API access, and on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry"; on Pro it must be turned on in `/config`. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Script API: `agent()`, `pipeline()`, `parallel()`, `phase()`, `log()`, and an `args` global; `agent()` accepts a JSON `schema` for structured output. Scripts cannot touch the filesystem or shell directly and cannot `import()`. `Date.now()` and `Math.random()` throw, so a relaunched run replays identically. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Hard limits: "Up to 16 concurrent agents by default" (configurable 1 to 256, needs v2.1.269+); "Up to 4,096 items in a single `parallel()` or `pipeline()` call"; "1,000 agents total per run"; "No mid-run user input". [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Saved workflows live in `.claude/workflows/` (project) or `~/.claude/workflows/` (personal) and become `/name` commands. **Plugins can ship workflows** in a `workflows/` directory, namespaced as `/plugin-name:workflow-name`. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Opt-in routes: the keyword `ultracode` in a typed prompt, a plain request ("use a workflow"), or `/effort ultracode` to make Claude plan a workflow for every substantive task. The keyword does **not** trigger from `-p` prompts, scheduled task prompts, or webhook payloads. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Resilience: runs are resumable in the same session with completed agents returning cached results; a run that hits a subscription usage limit pauses and continues after reset (v2.1.271+, at most two waits, interactive sessions only); a stalled agent auto-restarts up to five times. A run does **not** continue by itself if the session is backgrounded or exited. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Cost guardrails: a "Large workflow" warning appears above 25 agents or a projected 1.5 million tokens; it is advisory only. A size guideline (`small` under 5 agents, `medium` under 10, `large` under 50) defaults to `medium`, or `small` on Pro. [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- A bundled workflow, `/deep-research`, fans out searches, cross-checks sources, votes on claims, and marks unverifiable claims as unverified. The docs explicitly pitch adversarial cross-review between agents as a "repeatable quality pattern". [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- A third-party guide reports a `/batch` skill that splits one change across 5 to 30 worktree-isolated subagents. I found no `/batch` entry in the portion of the official changelog I read. [S, unverified] — [tokenrip.com](https://tokenrip.com/blog/claude-code-agent-teams)

**Scheduled, background, cloud and remote work**
- Cloud scheduled tasks (formerly "routines") "are in research preview." A task is a saved prompt plus repositories plus connectors that runs on Anthropic's cloud (or a self-hosted environment) on three trigger types: schedule, API (HTTP POST with bearer token), and GitHub events. Available on Pro, Max, Ultra, Team and Enterprise. Created at claude.ai/code/routines or with `/schedule`. [P] — [Scheduled tasks docs](https://code.claude.com/docs/en/routines.md)
- Limits: 100 scheduled runs per hour per account; 30 "Run now"/API fires per hour per task; "None of these hourly limits has overage." Runs "draw down subscription usage the same way interactive sessions do." Tasks belong to an individual account and are not shared with teammates. Claude pushes to `claude/`-prefixed branches. [P] — [Scheduled tasks docs](https://code.claude.com/docs/en/routines.md)
- 2.1.332 (25 Nov 2026) renamed the user-facing term: "say 'cloud scheduled task' instead of 'routine' or 'cloud schedule'; `/routines` still works". [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- In-session scheduling: 2.1.330 (20 Nov 2026) "Changed recurring scheduled tasks and `/loop` to run up to 30 days instead of 7 while their session keeps running." [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- `/goal`: "Set a completion condition with `/goal`. Claude keeps working until it's met, a model judges it impossible, or an error clears the goal." [P] — [Claude Code docs index](https://code.claude.com/docs/llms.txt)
- Other documented native surfaces: agent view ("Dispatch and monitor many sessions from one screen, including which ones need input"), cloud sessions with `--cloud` and `--teleport`, self-hosted environments, Remote Control from phone or browser, cross-session messaging, Desktop scheduled tasks ("daily reviews, dependency audits, or morning briefings"), channels (push webhooks into a running session), checkpointing and rewind, worktrees, Code Review on pull requests (Team and Enterprise), and `ultrareview` ("A deep, multi-agent cloud review"). [P] — [Claude Code docs index](https://code.claude.com/docs/llms.txt)

**Memory and instructions**
- Claude Code now reads `AGENTS.md` natively: "a repository already set up for other coding agents works without adding a `CLAUDE.md`, an import, or a setting." Requires v2.1.277+. **Default behaviour: AGENTS.md is read only when there is no CLAUDE.md** (or `CLAUDE.local.md`) at or above the working directory; a setting `claude-md-and-agents-md` loads both. [P] — [Memory docs](https://code.claude.com/docs/en/memory.md)
- Auto memory: "notes Claude writes itself based on your corrections and preferences", per repository, shared across worktrees, loading up to the first 200 lines or 25KB of `MEMORY.md`. [P] — [Memory docs](https://code.claude.com/docs/en/memory.md)
- Vendor size guidance: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." Imports "don't reduce its context cost". Path-scoped rules in `.claude/rules/` load only when matching files are touched. A `/doctor prompt-audit` command audits instruction files, rules, skills and subagents (v2.1.283+). [P] — [Memory docs](https://code.claude.com/docs/en/memory.md)

**Plugins, marketplaces, skills, hooks**
- Plugins can bundle skills, hooks, MCP servers, subagents and workflows; there are official and community marketplaces, private marketplaces, and org-level controls. A newer extension type, "mods", adds panes, commands and tool-call rules to the interface. [P] — [Claude Code docs index](https://code.claude.com/docs/llms.txt)
- 2.1.331 (23 Nov 2026) "Added `optionalDependencies` to plugin manifests". Managed marketplaces "will auto-update by default" on or after 30 Nov 2026. [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- 2.1.332 (25 Nov 2026) "Added skills from MCP servers (beta)" and "Added a `PreSkillShellCommand` hook event that can refuse a skill or command's inline shell commands as it loads". [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- Hooks now come in command, HTTP, prompt and MCP-tool types; prompt hooks accept model aliases. [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog); [Claude Code docs index](https://code.claude.com/docs/llms.txt)

**Cost visibility**
- `/usage`, per-agent token counts in the `/workflows` view, OpenTelemetry `gen_ai.usage.*` spans (2.1.331), and a spend-limit-aware cost confirmation for `/ultrareview` (2.1.330). [P] — [Claude Code changelog](https://code.claude.com/docs/en/changelog); [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)

**What users say**
- Stack Overflow's 2026 survey: among respondents using agents, Claude Code (66%) and GitHub Copilot (59%) were the most cited. [S, search summary of the survey] — [Stack Overflow 2026 survey](https://survey.stackoverflow.co/2026); [Stack Overflow blog, 6 Oct 2026](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/)
- Usage-limit and token-burn complaints are the dominant negative theme on Hacker News: threads titled "Claude Code users hitting usage limits 'way faster than expected'", "Excessive token usage in Claude Code", and "Claude Code sends 33k tokens before reading the prompt; OpenCode sends 7k". [U; I read titles and search summaries, not the full threads] — [HN 47586176](https://news.ycombinator.com/item?id=47586176); [HN 47096937](https://news.ycombinator.com/item?id=47096937); [HN 48883275](https://news.ycombinator.com/item?id=48883275)
- One HN commenter reports a session that "burned 50 million tokens in a loop" before being killed; another counters that for professionals, letting Claude spawn many subagents is generally worth it. [U, via search summary] — [HN 48239172](https://news.ycombinator.com/item?id=48239172)
- A "Show HN" put a rate-limit burndown in the status line, which signals users building their own limit visibility. [U] — [HN 48441132](https://news.ycombinator.com/item?id=48441132)

### Inferences
- The orchestration centre of gravity inside Claude Code has moved from "prompted delegation" (a skill telling Claude to spawn subagents) to "codified delegation" (a workflow script). For a template whose night mode is an orchestrator skill, the native equivalent of the orchestrator is now a saved workflow shipped in the plugin's `workflows/` directory.
- Agent teams are a poor foundation for unattended overnight runs: experimental, interactive-only, not resumable. Subagents plus workflows plus cloud scheduled tasks are the stable path.
- A workflow has "no mid-run user input" and does not survive session exit on its own. An overnight design still needs something outside the workflow (a cloud scheduled task, `/loop`, or `/goal`) to relaunch and to hold decision points. That gap is where a deputy-owner ruling agent still adds something.
- Native AGENTS.md reading changes the template's thin-CLAUDE.md pattern: because a CLAUDE.md is present, Claude Code by default reads CLAUDE.md only, so the `@AGENTS.md` import remains necessary and is the officially documented way to share one file.
- The vendor's own "under 200 lines" guidance supports a hub-and-spoke docs design and argues against large always-loaded instruction files.

### Gaps
- I read only the newest ~100KB of a 1.4MB changelog, so I could not date when dynamic workflows, `/goal`, auto memory, nested subagents, or cloud scheduled tasks first shipped. The API beta header `experimental-cc-routine-2026-04-01` suggests routines date from about April 2026, but that is an inference.
- The exact concurrent-subagent limit outside workflows was referenced but not read.
- No Anthropic blog or news post was fetched; all Claude Code facts come from docs and the changelog.
- User sentiment for Claude Code rests on HN thread titles and search summaries. I did not read r/ClaudeAI or r/ClaudeCode threads directly, and found no dated H2 2026 thread praising workflows or agent teams specifically.

---

## 2. What have GitHub Copilot, OpenAI Codex and Cursor shipped in 2026?

### Takeaway
All three now ship the same core set natively: custom agents defined in repo files, Agent Skills (SKILL.md), AGENTS.md, subagents, cloud agents that open pull requests, scheduled or event-triggered automations, and some form of memory. GitHub went furthest on memory in late 2026 (Memory generally available plus "dreaming", which proposes skill and instruction improvements as pull requests); Cursor went furthest on always-on automations and an agent SDK.

### Cited Findings

**GitHub Copilot**
- 15 Jan 2026: agentic memory entered public preview for all paid Copilot plans; memories auto-expired after 28 days. [P title, details via search summary] — [GitHub Changelog, 15 Jan 2026](https://github.blog/changelog/2026-01-15-agentic-memory-for-github-copilot-is-in-public-preview/)
- 28 Oct 2026: GitHub announced "GitHub intelligence". **Copilot Memory is generally available** on paid plans and works across the Copilot app, CLI, VS Code, cloud agent, code review, Slack, Teams and GitHub Mobile. "Copilot sessions autonomously generate and curate memories, learning from every interaction." [P] — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)
- Same post: **Copilot dreaming** (public preview, opt-in, consumes AI credits) has three dream types: personal memory curation; repository customization, which "manages repository memories and proposes improvements to skills and custom instruction files"; and code review customization. "Changes to checked-in skills and instructions are proposed in pull requests for your team to review." [P] — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)
- Same post, vendor numbers: among preview CLI sessions that used memory, 93% showed better adherence to developer preferences and 42% showed more efficient workflows. [V] — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)
- Same post: cross-repository code search and semantic search for Copilot, and a `/research` command that traces implementations across repositories. [P] — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)
- Agent HQ: GitHub describes Mission Control as a single place to assign, steer and track work across agents, with third-party agents (Anthropic, OpenAI, Google, Cognition, xAI) arriving under a paid Copilot subscription. [P, announcement blog; read via search summary] — [GitHub Blog: Introducing Agent HQ](https://github.blog/news-insights/company-news/welcome-home-agents/)
- Claude and Codex agents entered public preview on GitHub and VS Code in early February 2026 (one source says 4 Feb 2026). [S] — [Customer newsletter, 13 Feb 2026](https://github.com/briancl2/CustomerNewsletter/discussions/18); [fundesk.io](https://www.fundesk.io/github-agent-hq-multi-agent-development-guide)
- 11 Mar 2026: custom agents generally available in JetBrains IDEs, agent hooks in preview. [P title, details via search summary] — [GitHub Changelog, 11 Mar 2026](https://github.blog/changelog/2026-03-11-major-agentic-capabilities-improvements-in-github-copilot-for-jetbrains-ides/)
- Custom agents are `.agent.md` files in the repository; skills are `SKILL.md` folders discovered in `.github/skills`, `.claude/skills`, `.agents/skills` or `~/.copilot/skills/`. [S] — [buildingagenticai.com guide](https://buildingagenticai.com/blog/github-copilot-practical-guide/); official concept page: [About cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- The product formerly called "coding agent" is documented as "cloud agent"; hooks can run commands during agent work for validation or logging. [P, read via search summary] — [About cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)

**OpenAI Codex**
- Newest CLI release is **0.172.0, dated 24 Nov 2026**. 0.171.0 (20 Nov 2026) "Added GPT-6.2 Sol and Astra to model catalogs, with Sol as the default catalog selection", added `/rc` and `/remote` "to manage local remote control and display device pairing codes", and exposed "thread costs in statusline state". The old changelog URL now redirects to learn.chatgpt.com. [P] — [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- Subagents: 0.171.0 added "opt-in item-boundary interrupts for subagents"; 0.172.0 preserves queued child-agent replies when a parent turn is interrupted. Goals exist in the TUI; cloud threads and a cloud plugin catalog exist. [P] — [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- Subagents reached general availability in CLI v0.115.0 on 16 Mar 2026 with up to six concurrent; later releases enable them by default and spawn them when AGENTS.md or a skill asks. [S] — [codex.danielvaughan.com, 27 Mar 2026](https://codex.danielvaughan.com/2026/03/27/codex-cli-in-2026-whats-new/); [IntuitionLabs](https://intuitionlabs.ai/articles/openai-codex-app-ai-coding-agents)
- Skills and app automations launched 2 Feb 2026; automations were revamped in March 2026 with local or worktree execution and a template gallery; a June 2026 "Record & Replay" feature turns a demonstrated workflow into a reusable skill. [S] — [Agent Skills guide](https://yisusvii.github.io/posts/claude-code-codex-skills-devops-sre-cloud/); [codex.danielvaughan.com](https://codex.danielvaughan.com/2026/03/27/codex-cli-in-2026-whats-new/); [Agentic Index tracker](https://agenticindex.io/change-log/openai-codex)
- Memories are off by default and stored locally; sources disagree on the path. AGENTS.md is read from global plus repo root down to the working directory, capped at 32 KiB by default. [S] — [aiagentmemory.org](https://aiagentmemory.org/articles/codex-memory/); [memoryplugin blog](https://blog.memoryplugin.com/does-codex-remember-past-conversations/)
- An enterprise plugin system arrived in March 2026, and the Codex app merged into the ChatGPT desktop app on 9 Jul 2026. [S] — [Wikipedia: Codex (AI agent)](https://en.wikipedia.org/wiki/OpenAI_Codex_(AI_agent))

**Cursor**
- 5 Mar 2026: Automations launched, described as always-on agents that run on triggers and instructions you define. [S, from changelog summary] — [Cursor changelog](https://cursor.com/changelog)
- 2 Apr 2026: Cursor 3.0 introduced the Agents Window to "run many agents in parallel across repos and environments" (local worktrees, cloud, remote SSH), plus an Await tool. [P title, details via search summary] — [Cursor 3.0 changelog](https://cursor.com/changelog/3-0)
- 24 Apr 2026 (Cursor 3.2): `/multitask` launches async subagents in parallel so the parent is not blocked. [S] — [Rafał Sarniak, June 2026](https://rafalsarniak.com/en/articles/cursor-multitask-mode-and-the-latest-features-june-2026/)
- 20 May 2026 (Cursor 3.5): Automations moved into the Agents Window, gained multi-repo support and can run with no repository. [P title, details via search summary] — [Cursor changelog, 20 May 2026](https://cursor.com/changelog/05-20-26)
- 13 Oct 2026: Origin App Marketplace, over 20 integrations, "open to public submissions". 16 Oct 2026: cloud agent canvases and a beta Environments API; environments support up to 300 repositories. 20 Oct 2026: "The Agent SDK is generally available today" (agents defined as code projects, tested with evals, deployed to Cursor or your own infrastructure). 5 Nov 2026: cloud agents build, host and share live apps. 6 Nov 2026: realtime voice calls with agents, including on Cursor for iOS. [P] — [Cursor changelog](https://cursor.com/changelog)
- 12 Nov 2026: Automations can open pull requests ready for review. [S, search summary; not on the page I fetched] — [Releasebot: Cursor](https://releasebot.io/updates/cursor)
- Cursor supports AGENTS.md, `.cursor/rules` (`.mdc` files), SKILL.md skill folders and `hooks.json`; team-managed hooks are reported as Enterprise-only. [S] — [clawdocx.com](https://clawdocx.com/ai-agents/cursor); [aimec.io](https://aimec.io/youre-using-cursor-ai-wrong/)

### Inferences
- The cross-tool bet on AGENTS.md plus Agent Skills is validated: all four vendors read both, and Copilot explicitly discovers skills in `.claude/skills`.
- GitHub's "dreaming" is the first mainstream vendor feature that edits a team's skills and instruction files based on experience, and it does so through pull requests. That is the same "provisional change, ratified by merge" pattern as a night-branch ratification, applied to the governance files themselves.
- Custom-agent file formats have not converged (`.claude/agents/*.md`, `.agent.md`, Cursor SDK projects), so a template's agent personas still need per-tool handling even though skills are portable.
- Every vendor now has a "many agents, one dashboard" surface (agent view, Mission Control, Agents Window, Codex app). Progress visibility for parallel agents is table stakes rather than a differentiator.

### Gaps
- Most Copilot, Codex and Cursor facts before October 2026 come from secondary sources; I verified only the 28 Oct 2026 GitHub post, the November 2026 Codex changelog entries, and the Oct to Nov 2026 Cursor changelog entries on primary pages.
- I could not confirm from a primary source: Codex memory defaults and paths, Codex cloud scheduled triggers, Copilot custom-agent schema, Copilot Spaces status in 2026, or whether Cursor has a native memory feature in late 2026.
- Pricing: sources conflict on Cursor plan names and prices (one lists Pro $20 / Pro+ $60 / Ultra $200, another Plus $8 / Premium $30 / Super $100 / Ultra $200). Not resolved. — [checkthat.ai](https://checkthat.ai/brands/cursor/pricing); [clawdocx.com](https://clawdocx.com/ai-agents/cursor)
- Not covered at all: Google (Gemini CLI, Jules, Antigravity), Amazon Kiro, Windsurf, OpenCode.

---

## 3. What are Hermes Agent and OpenClaw, and which features are users enthusiastic about?

### Takeaway
Both are MIT-licensed, self-hosted, always-on personal agents reached through chat apps rather than an IDE; they are the two most-starred agent projects on GitHub (OpenClaw about 395k stars, Hermes about 267k on 28 Nov 2026). OpenClaw's draw is channel breadth and ecosystem; Hermes's draw is a built-in learning loop where the agent writes and improves its own skills and curates its own memory. The same features drive the loudest criticism: security exposure, memory poisoning, and token cost.

### Cited Findings

**Hermes Agent (Nous Research)**
- 266.7k stars, 60.5k forks, MIT licence (28 Nov 2026). [P] — [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- README feature claims: "Agent-curated memory with periodic nudges"; FTS5 session search with LLM summarization for cross-session recall; "Autonomous skill creation after complex tasks. Skills self-improve during use."; compatible with the agentskills.io standard; "Telegram, Discord, Slack, WhatsApp, Signal, and CLI — all from a single gateway process."; "Built-in cron scheduler with delivery to any platform."; "Spawn isolated subagents for parallel workstreams."; "Six built-in terminal backends — local, Docker, SSH, Modal, Daytona, and Vercel Sandbox"; "Use any model you want". [P, project's own claims] — [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- Hermes can import settings, memories and skills from OpenClaw, Claude Code, Codex CLI or Cursor. [P] — [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- Memory layout reported as `MEMORY.md`, `USER.md`, SQLite FTS5 session search, and self-written skills. [S] — [dooza.ai comparison](https://www.dooza.ai/blog/hermes-agent-vs-openclaw)
- "The agent's 'growth' features, including persistent memory and self-learning capabilities, attracted a wave of users migrating from OpenClaw." [S] — [BigGo Finance](https://finance.biggo.com/news/aKUaD54BNl__-4_GUEb4)

**OpenClaw**
- 395.4k stars, 83.0k forks, MIT licence (28 Nov 2026). Stewarded by the OpenClaw Foundation, "an independent 501(c)(3)"; "has no paid tier, hosted service, or token"; donors include Amazon, OpenAI and Red Hat. [P] — [openclaw/openclaw](https://github.com/openclaw/openclaw)
- README: "The AI that really does things. Any OS. Any Platform."; channels "Discord, iMessage, Slack, Teams, Telegram, WhatsApp, and 20+ more"; "Companion apps and nodes add voice, Canvas, camera, screen, and device-local actions"; plugins shared through ClawHub. [P] — [openclaw/openclaw](https://github.com/openclaw/openclaw)
- Stated security posture: "Treat inbound messages as untrusted input."; "DM-capable channels pair unknown senders by default"; but "Tools run on the host for the main session unless you configure sandboxing." [P] — [openclaw/openclaw](https://github.com/openclaw/openclaw)
- Ecosystem size reported as 44K skills and 50+ platforms. [S] — [Composio comparison](https://composio.dev/content/openclaw-vs-hermes-agent)
- Whether OpenClaw self-improves is disputed: one source says its skills are human-written, another says background learning now maintains the agent's "Workshop" skills. [S, conflict unresolved] — [Turing Post](https://www.turingpost.com/p/hermes); [Composio](https://composio.dev/content/openclaw-vs-hermes-agent)

**Enthusiasm and criticism**
- Praised for OpenClaw: deterministic cron scheduling, multi-agent workflows, 20+ channels, built to be always on. Complaints: update instability that breaks message delivery, and memory cross-contamination between projects. [S] — [o-mega.ai](https://o-mega.ai/articles/hermes-agent-vs-openclaw-which-open-agent-wins-2026); [aiengineerinsights.com](https://aiengineerinsights.com/blog/hermes-agent-vs-openclaw/)
- Token cost: "out-of-control token consumption is among the most common complaints"; one user reported $130 in five days of normal personal-agent use; one Hermes case found 69% of tokens going to context replay in a 12-hour session; one user reports 15 to 20k input tokens per Telegram message versus 6 to 8k in the CLI. [S quoting U] — [MarkTechPost, 22 Nov 2026](https://www.marktechpost.com/2026/11/22/best-personal-ai-agents-2026/); [o-mega.ai](https://o-mega.ai/articles/hermes-agent-vs-openclaw-which-open-agent-wins-2026)
- Security: SecurityScorecard reportedly found over 40,000 misconfigured OpenClaw instances exposed to the internet in February 2026. [S, original report not read] — [o-mega.ai](https://o-mega.ai/articles/hermes-agent-vs-openclaw-which-open-agent-wins-2026)
- Academic work in 2026 targets exactly the loved features. A memory-poisoning study found Hermes "substantially more vulnerable than OpenClaw across both metrics and all attack classes", partly because persistent memory is injected into the system prompt as a frozen snapshot at session start. A second paper is titled "Practice Makes Unsafe: Skill Misevolution in Self-Improving LLM Agents". [P for titles; findings via search summary, papers not read in full] — [arXiv 2606.04329](https://arxiv.org/pdf/2606.04329); [arXiv 2608.12851](https://arxiv.org/pdf/2608.12851)

### Inferences
- The popularity of both projects shows demand for four things coding harnesses were slow to offer: an agent that is reachable from a phone chat app, that runs while the user is away, that remembers, and that gets better without the user writing configuration. Vendors answered each in 2026 (Remote Control and mobile apps, cloud scheduled tasks and automations, auto memory, Copilot dreaming).
- Self-improving skills are the feature with the widest gap between enthusiasm and safety evidence. A template that treats skills and agents as protected governance files, changed only by owner-ratified merge, sits on the cautious side of that gap; GitHub's pull-request-gated dreaming is the vendor design closest to it.
- Hermes's importer for Claude Code, Codex and Cursor settings suggests Markdown skills and memory files are now treated as a portable asset across harnesses.

### Gaps
- No Reddit or Hacker News threads on Hermes or OpenClaw were read directly; enthusiasm claims come from comparison blogs, several of which are vendor-affiliated or affiliate-style.
- OpenClaw's README excerpt did not cover memory, cron/heartbeat, or multi-agent routing; those were not verified on a primary source.
- I did not establish the origin story or launch dates of either project, nor release version numbers.
- Star counts differ between sources by date (for example 387.4k versus 395.4k for OpenClaw); the figures above are from the repos on 28 Nov 2026.

---

## 4. What are users most loudly demanding, praising and complaining about in H2 2026?

### Takeaway
The clearest quantitative signal is about trust: developers use agents heavily but trust output mainly when it is easy to verify. The loudest complaint across every tool is unpredictable cost, expressed as subscription limits draining (Claude Code), surprise usage bills (Cursor) and runaway token spend (OpenClaw, Hermes). Persistent memory and long-running or scheduled autonomy are the features vendors and open-source projects raced hardest to ship.

### Cited Findings

**Trust and verification**
- Stack Overflow 2026 survey (results published 6 Oct 2026): about 48% of roughly 14,000 respondents trust AI output when it is easy to verify; only 6.6% trust it "for many tasks, including important work decisions". [P survey, read via search summary] — [Stack Overflow 2026 survey](https://survey.stackoverflow.co/2026); [Stack Overflow press release](https://stackoverflow.co/company/press/archive/stack-overflow-annual-developer-survey-ai-trust-conditional/)
- Same survey: coding assistants or agents are used by 66% of respondents; "automated agent workflows" by 26.2%. [S summary of P] — [The Register, 10 Oct 2026](https://www.theregister.com/software/2026/10/10/stack-overflow-survey-finds-devs-hooked-on-ai-but-not-totally-sold-on-its-judgment/5301662)
- Source attribution matters: 93% per Stack Overflow's blog, 79% per other coverage; the two figures probably come from different questions. [conflict noted] — [Stack Overflow blog](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/); [itbrief.asia](https://itbrief.asia/story/stack-overflow-survey-shows-developers-trust-ai-with-caveats)
- Vendors now sell verification as a feature: Claude Code's workflow docs promote having "independent agents adversarially review each other's findings before they're reported", and list unverifiable claims as "unverified". [P] — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)

**Cost, limits and token burn**
- Claude Code: HN threads on limits hit "way faster than expected", excessive token usage, and a comparison claiming 33k tokens of harness overhead versus 7k for OpenCode. [U] — [HN 47586176](https://news.ycombinator.com/item?id=47586176); [HN 47096937](https://news.ycombinator.com/item?id=47096937); [HN 48883275](https://news.ycombinator.com/item?id=48883275)
- Claude Code: an Ask HN thread (dated roughly October 2026 by search metadata) reports a $100 plan's 5-hour limit burning down far faster than expected. [U, date approximate] — [techbytes.app summary](https://techbytes.app/posts/ask-hn-anyones-claude-code-session-finishing-quickly-from-yesterday/)
- Vendors acknowledge multi-agent cost in their own docs: agent teams "use significantly more tokens than a single session"; with ultracode on, a session "reaches a session or weekly limit sooner". [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams); [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Cursor: reviews cite "unpredictable usage-based costs; surprise bills; contentious pricing changes"; cloud agents are billed separately at API pricing; one quoted Reddit user reports $20 to $30 per day. [S quoting U] — [jetadmin.io review](https://www.jetadmin.io/blog/cursor-review/); [sinatra.dev](https://www.sinatra.dev/blog/cursor-cloud-agents-explained)
- Cost visibility is being added in response: Codex 0.171.0 (20 Nov 2026) exposes thread costs in the status line; Claude Code shows per-agent token usage in `/workflows` and warns on large runs. [P] — [Codex changelog](https://learn.chatgpt.com/docs/changelog); [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)

**Memory**
- A cottage industry of third-party memory add-ons for Codex exists (several "best memory for Codex 2026" comparison pages), which indicates the native feature was seen as insufficient. [S] — [tryglen.com](https://tryglen.com/best-memory-for/codex); [memoryrouter.ai](https://memoryrouter.ai/compare/best-memory-for-codex-2026)
- GitHub positioned memory as the headline of its 28 Oct 2026 release: "Agents should understand more than your codebase—they should understand how your team works." [V] — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)

**Parallel agents, long-running autonomy, remote control**
- Shipped by every vendor in 2026 (see sections 1 and 2): Claude Code agent view, workflows, `/goal`, Remote Control; Cursor Agents Window, `/multitask`, Automations, iOS voice; Codex subagents, automations, `/remote`; Copilot Mission Control. [P/S as marked above] — [Claude Code docs index](https://code.claude.com/docs/llms.txt); [Cursor changelog](https://cursor.com/changelog); [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- Unreliable autonomy is acknowledged in vendor docs: agent-team teammates "may stop after encountering errors instead of recovering"; "The lead can stop early too, deciding the team is finished before all tasks are actually complete". [P] — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences
- Verification that produces checkable evidence, with a label for who ran it, matches the survey's central finding (trust when easy to verify) better than any orchestration feature does. This is the template feature least absorbed by vendors.
- Cost predictability is an unmet need. A template that tiers models per agent and avoids delegating tiny tasks is addressing the top complaint, and native per-agent `model` and `effort` fields now make that tiering enforceable rather than advisory.
- "Spec-driven flows" and "slop" were named in the brief as possible themes; I found no dated H2 2026 evidence for either in this pass, so they should not be asserted from these notes.

### Gaps
- No JetBrains survey data was retrieved.
- No direct reading of Reddit threads; no Simon Willison or other named practitioner posts were retrieved.
- I did not find sourced H2 2026 user sentiment on spec-driven development, worktree workflows, self-improving skills inside coding harnesses, or mobile control. Demand for these is inferred from what vendors chose to ship.
- The Stack Overflow figures were read through search summaries, not the survey pages themselves; verify percentages before quoting.

---

## 5. Which third-party template or scaffolding features have been made redundant by native features?

### Takeaway
I found no source that directly surveys which scaffolding has become redundant, so this section is mostly inference from the primary docs above. On that basis, the mechanical layer of a template (delegation, model tiering, agent memory, scheduling, save points, briefings, cross-tool instruction loading) is now native in Claude Code, while the judgment layer (risk-tiered evidence gates, a non-technical owner's docs brain, owner-proxy rulings, fitness-for-use verdicts) is not.

### Cited Findings
Each row cites the native feature; the "overlap" judgment is mine.

- Hand-built orchestrator that delegates stories to builder subagents → native dynamic workflows (script holds the plan; up to 1,000 agents; resumable; shippable in a plugin's `workflows/` directory). — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Cost-tiering by convention → native `model` and `effort` per subagent, per teammate, and per workflow stage. — [Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- Custom agent-memory files → native `memory` field with `.claude/agent-memory/<name>/`, plus auto memory per repository. — [Create custom subagents](https://code.claude.com/docs/en/sub-agents); [Memory docs](https://code.claude.com/docs/en/memory.md)
- Overnight autonomous mode started by hand → native cloud scheduled tasks (schedule, API and GitHub triggers; runs with the laptop closed; pushes to `claude/` branches), `/loop` up to 30 days, and `/goal`. — [Scheduled tasks docs](https://code.claude.com/docs/en/routines.md); [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- "Save point" and "go back" skills → native checkpointing ("Track, rewind, and summarize edits and conversation state"). — [Claude Code docs index](https://code.claude.com/docs/llms.txt)
- Morning briefing after unattended work → Desktop scheduled tasks are documented for "morning briefings"; `/recap` exists as a command. — [Claude Code docs index](https://code.claude.com/docs/llms.txt); [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- CLAUDE.md shim that imports AGENTS.md → native AGENTS.md reading (v2.1.277+), though only when no CLAUDE.md exists by default. — [Memory docs](https://code.claude.com/docs/en/memory.md)
- Independent QA agent and code review skill → native `/code-review`, Code Review on pull requests, and multi-agent `ultrareview`. — [Claude Code docs index](https://code.claude.com/docs/llms.txt)
- Research-analyst agent → bundled `/deep-research` workflow with cross-checking and claim voting. — [Dynamic workflows docs](https://code.claude.com/docs/en/workflows.md)
- Self-maintaining docs and skills → GitHub Copilot dreaming proposes skill and instruction changes by pull request (public preview, 28 Oct 2026). — [GitHub Changelog, 28 Oct 2026](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/)
- Instruction-file hygiene checks → `/doctor prompt-audit` audits CLAUDE.md, AGENTS.md, rules, skills and subagents (v2.1.283+). — [Memory docs](https://code.claude.com/docs/en/memory.md)
- Template distribution and updates → plugin marketplaces with auto-update and `optionalDependencies`. — [Claude Code changelog](https://code.claude.com/docs/en/changelog)

### Inferences
- **Largely absorbed (keep only as thin wrappers):** save-point and go-back; the mechanics of delegation and model tiering; agent memory storage; scheduling an unattended run; basic code review; web research fan-out; the AGENTS.md bridge.
- **Partly absorbed (native primitive exists, the policy on top does not):** night shift. Vendors provide the engine (workflows, cloud scheduled tasks, goals, worktrees) but not the decision protocol (decide / assume / branch / park / stop), the night-branch ratification model, or a deputy-owner role. Workflows explicitly have "no mid-run user input", which is the exact gap an owner-proxy fills.
- **Not absorbed (still differentiating):** risk-tiered change classification with deterministic triggers; evidence gates with provenance labels; a plain-English docs brain for a non-technical owner (spec, decisions log, house rules); budgeted owner questions; fitness-for-intended-use go-live verdicts; portfolio mode. Nothing in the vendor docs I read offers these.
- **New native primitives worth building on:** plugin-shipped workflows (rewrite the night orchestrator as a saved workflow with schema-validated builder reports); `TaskCompleted` / `SubagentStop` / `PreSkillShellCommand` hooks as real gate enforcement points, moving gates from instruction to harness; `isolation: worktree` per builder; `effort` per agent; API and GitHub triggers on cloud scheduled tasks to start a night run or run the proof command on push; `/goal` as the keep-going loop; `/doctor prompt-audit` inside the doc-sync check.
- **Constraints to design around:** plugin subagents ignore `hooks`, `permissionMode` and `mcpServers`, so gate hooks must be registered at plugin level, not on the agent; agent teams do not work headless; cloud scheduled tasks are research preview, per-account, and draw down the owner's subscription; the `ultracode` keyword does not fire from scheduled prompts, so a scheduled night run must call a saved workflow by name and have a `Workflow(<name>)` allow rule.
- **Cross-tool caveat:** skills and AGENTS.md are portable across all four vendors, but workflows, hooks and agent definitions are not. The more the template leans on Claude Code's workflow runtime, the wider the gap between its Claude Code experience and its Codex / Copilot / Cursor experience.

### Gaps
- No external source (blog, forum, survey) was found stating that specific third-party templates or scaffolds have become redundant; the mapping above is my reading of vendor docs against the template's feature list.
- I did not check whether competing templates or plugin collections (for example spec-driven kits or "superpowers"-style skill packs) have themselves pivoted to native workflows in 2026.
- I did not verify hook behaviour for `TaskCompleted` or `SubagentStop` inside workflow agents specifically; confirm in the hooks reference before designing gates around them.
