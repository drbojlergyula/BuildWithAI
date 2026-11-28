# Dynamic per-task model routing and escalation for AI coding agents (state: 28 Nov 2026)

Reading notes: all prices and doc statements were fetched on 2026-11-28 unless another date is given. "Measured" = a number from a benchmark or logged test; "opinion" = an unmeasured claim. Vendor benchmarks are measured but self-reported. Dollar examples under "Inferences" are my own arithmetic from the cited price tables, not sourced figures.

## 1. What mechanisms exist today for per-agent and per-task model selection (Claude Code, Codex, Copilot, Cursor)?

### Takeaway
Claude Code already supports dynamic routing natively: the orchestrator can pass a per-invocation `model` alias on each Agent tool call, which overrides the subagent's static frontmatter `model`; on top of that there are per-agent `effort`, `opusplan`, the advisor tool (cheap executor consults a stronger model mid-task), and fallback chains. Codex has the same spawn-time override; Copilot and Cursor mainly offer vendor-run "Auto" routers rather than orchestrator-controlled routing.

### Cited Findings

**Claude Code — subagent model selection**
- Frontmatter `model` accepts "`sonnet`, `opus`, `haiku`, `fable`, a full model ID such as `claude-opus-5-5`, or `inherit`". — [Claude Code docs: subagents](https://code.claude.com/docs/en/sub-agents)
- Precedence, first match wins: (1) "The per-invocation `model` parameter, which Claude can pass when it starts the subagent. On an Agent tool call, the parameter takes a model alias, not a full model ID or `inherit`"; (2) the `model` field in the subagent definition; (3) `CLAUDE_CODE_SUBAGENT_MODEL`; (4) the main conversation's model. So a static tier in frontmatter is a default the orchestrator can override per task. — [Claude Code docs: subagents](https://code.claude.com/docs/en/sub-agents)
- "By default, a subagent you define runs on the same model as the conversation that starts it." Switching the main model with `/model` also reaches subagents that inherit. — [subagents](https://code.claude.com/docs/en/sub-agents); [model config](https://code.claude.com/docs/en/model-config)
- `CLAUDE_CODE_SUBAGENT_MODEL` plus `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (v2.1.257+) forces one model on all subagents. — [subagents](https://code.claude.com/docs/en/sub-agents)
- Built-in Explore no longer defaults to Haiku: it uses "the parent conversation's model" (on subscription/Console it "runs on the Opus model that the `opus` alias resolves to"). To make it cheap, define a project subagent named `Explore` with `model: haiku`. — [subagents](https://code.claude.com/docs/en/sub-agents)
- Subagent frontmatter also takes `effort` (`low`…`max`), which "Overrides the session effort level". — [subagents](https://code.claude.com/docs/en/sub-agents)
- A resumed subagent "retain[s] their full conversation history, including all previous tool calls, results, and reasoning", and if Claude passed an alias "the subagent keeps that alias when it resumes". (Implication for escalation: resuming keeps the same tier; a higher tier means a new subagent instance.) — [subagents](https://code.claude.com/docs/en/sub-agents)
- "a subagent's context window is sized by its own model, not the parent's." — [subagents](https://code.claude.com/docs/en/sub-agents)

**Claude Code — aliases, effort, opusplan, fallback**
- Aliases: `fable` ("hardest and longest-running tasks"), `opus` (resolves to Opus 5.5 on the Anthropic API), `sonnet` (Sonnet 5.5), `haiku` (Haiku 5.5), `best` (= `opus`), `opusplan`. — [model config](https://code.claude.com/docs/en/model-config)
- `opusplan`: "uses `opus` during plan mode, then switches to `sonnet` for execution". — [model config](https://code.claude.com/docs/en/model-config)
- Effort levels `low, medium, high, xhigh, max` on Fable, Opus 5.5, Sonnet 5.5, Haiku 5.5; defaults to `medium` on Fable 5.2 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5. — [model config](https://code.claude.com/docs/en/model-config)
- Fallback: `--fallback-model sonnet,haiku` / `fallbackModel` setting, max three models; runs only when "the primary model is overloaded, unavailable, or returns another non-retryable server error"; "The switch lasts for the current turn only"; also applied to subagents. This is an availability fallback, not a difficulty escalation. — [model config](https://code.claude.com/docs/en/model-config)

**Claude Code — advisor tool (cheap executor, strong consultant)**
- "The advisor tool lets Claude consult a second, typically stronger model at key moments during a task, such as before committing to an approach, when stuck on a recurring error, or before declaring a task complete." Marked experimental. — [Claude Code docs: advisor](https://code.claude.com/docs/en/advisor)
- Enabled via `/advisor`, `advisorModel` setting, or `--advisor`. "Subagents inherit the configured advisor and apply the same pairing check against their own model." — [advisor](https://code.claude.com/docs/en/advisor)
- Timing is not controllable by rule: "the timing is model-driven rather than rule-based… There is no setting to cap or force advisor calls". — [advisor](https://code.claude.com/docs/en/advisor)
- Advisor must rank at or above the main model; e.g. Sonnet 5.5 main accepts Fable, Opus 5+, or Sonnet 5.5; a Fable 5.2 main only accepts a Fable 5.2 advisor. — [advisor](https://code.claude.com/docs/en/advisor)
- Docs' own comparison table: advisor = stronger model "At decision points mid-task"; `opusplan` = during plan mode; subagents with `model` = "For the entire delegated subtask"; `/model` = "From the next request onward". — [advisor](https://code.claude.com/docs/en/advisor)
- Not available on Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. — [advisor](https://code.claude.com/docs/en/advisor)

**Claude Code — official cost guidance**
- "Sonnet handles most coding tasks well and costs less than Opus. Reserve Opus for complex architectural decisions or multi-step reasoning… For simple subagent tasks, specify `model: haiku`". — [Claude Code docs: costs](https://code.claude.com/docs/en/costs)
- Agent teams: "Use Sonnet for teammates"; "Agent teams use approximately 7x more tokens than standard sessions when teammates run in plan mode". — [costs](https://code.claude.com/docs/en/costs)

**OpenAI Codex**
- Custom agent TOML files set `model` and `model_reasoning_effort`; without them "the subagent inherits the parent agent's model and reasoning effort." — [Codex docs: subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) (redirect target of developers.openai.com/codex/subagents)
- Spawn-time override exists: "Explicit spawn values override `agents.default_subagent_model` and `agents.default_subagent_reasoning_effort`"; the docs say to "request a specific model or reasoning effort in your prompt". A custom agent file's own value "takes precedence". — [Codex docs: subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- Doc guidance: "Use `gpt-6-luna` for lighter, lower-cost work"; "If you select GPT-6 Luna explicitly, start with `high`. For GPT-6 Astra, start with `low`"; "Subagent workflows consume more tokens than comparable single-agent runs." — [Codex docs: subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- Unverified community report that Codex subagents appeared to inherit the parent model despite an agent file naming another. — [OpenAI community thread](https://community.openai.com/t/issue-where-chatgpt-codex-sub-agents-inherit-the-parent-model-instead-of-using-the-model-specified-in-the-agent-configuration/1386539)

**GitHub Copilot**
- Auto model selection combines availability routing with task-complexity routing; three tiers (Efficiency, Balance, Intelligence); routing happens "along natural cache boundaries and large drifts in conversation complexity". Paid plans "qualify for a 10% discount on model costs" when using Auto; "Usage is still charged based on the model auto selects". — [GitHub docs: auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)
- Task-based Auto routing shipped in VS Code (May 2026) and Copilot CLI (June/July 2026). — [GitHub changelog, VS Code](https://github.blog/changelog/2026-05-28-auto-model-selection-now-routes-based-on-your-task-in-vs-code); [GitHub changelog, CLI](https://github.blog/changelog/2026-06-30-copilot-cli-auto-model-selection-routes-based-on-task/)

**Cursor**
- Auto has three modes: Cost mode is a flat per-token rate regardless of model ($1.25/M input, $6.00/M output, $0.25/M cache read per the pricing help page); Balance and Intelligence bill at the chosen model's API rate. (From search-result summaries of Cursor docs; not fetched directly.) — [Cursor docs: models and pricing](https://cursor.com/docs/models-and-pricing); [Cursor help: pricing](https://cursor.com/help/account-and-billing/pricing)
- Built-in subagents pick their model automatically; custom subagents default to `inherit` and can set `model` in YAML frontmatter. — [Cursor help: available models](https://cursor.com/help/models-and-usage/available-models)
- User complaints that subagents ran on pricier models than the user selected. — [Cursor forum](https://forum.cursor.com/t/the-subagents-use-much-pricey-models-despite-theyre-not-active-or-selected/166166); [Cursor forum](https://forum.cursor.com/t/agent-launches-expensive-task-subagents-high-tier-models-without-explicit-user-consent/165267)

### Inferences
- In Claude Code, "dynamic assignment" needs no new infrastructure: keep the frontmatter tier as the default and let the orchestrator (or a skill instruction) pass a different `model` alias for a specific packet. The same is true in Codex via spawn values. In Copilot and Cursor the realistic option is choosing an Auto tier, not orchestrator-controlled escalation.
- Escalating an already-running subagent is not an in-place operation in Claude Code: resume keeps the alias, so escalation = spawn a new, stronger subagent with a fresh context and a handoff packet (see section 4).
- The advisor is the only Claude Code mechanism that raises intelligence mid-task without changing the executor's model or cache, but the trigger is the executor's own judgment, which section 5 shows is the weakest kind of signal.
- Silent inheritance is a cost trap in both directions across all four tools: an unset `model` means a subagent runs at the orchestrator's (most expensive) tier.

### Gaps
- Whether GitHub Copilot custom agents can pin a `model` per agent was not confirmed from docs.github.com in this pass.
- Cursor facts come from search summaries of the docs, not a direct page read; the Cursor Router doc (cursor.com/docs/cursor-router) was not read.
- The last ~35k characters of the Claude Code model-config page (and ~15k of the subagents page) were not read; details about `CLAUDE_CODE_SUBAGENT_MODEL` behaviour there come only from the subagents page.

## 2. What does the research say about LLM routing and cascades?

### Takeaway
Routing and cascade papers report large savings (26% to 98%) at near-equal quality, but almost all of it is measured on single-turn question answering with a quality estimator trained on in-distribution data; the one code-specific cascade found reports a more modest average of 26%. No paper found measures routing or escalation inside multi-step coding agents.

### Cited Findings
- FrugalGPT (Chen, Zaharia, Zou; May 2023): a learned LLM cascade can "match the performance of the best individual LLM" (GPT-4) "with up to 98% cost reduction", or improve accuracy by 4% at the same cost; premise is that API prices then differed by up to two orders of magnitude. Measured, on query-answering datasets. — [arXiv 2305.05176](https://arxiv.org/abs/2305.05176)
- RouteLLM (Ong et al.; June 2024, v4 Feb 2025): learned routers between a strong and weak model cut costs "by over 2 times in certain cases" without compromising quality, and transfer when the model pair is swapped at test time. Measured, chat benchmarks. — [arXiv 2406.18665](https://arxiv.org/abs/2406.18665)
- Model Cascading for Code (Chen et al.; May 2024, v2 Feb 2025): black-box cascade for code completion that uses self-generated tests to decide whether to escalate to a larger model; "reduces costs by an average of 26%, and up to 70% in the best case" while maintaining or improving accuracy. Measured, function-level code benchmarks. — [arXiv 2405.15842](https://arxiv.org/abs/2405.15842)
- 2026 survey (Moslem and Kelleher, TMLR): quality estimation is "the critical factor for model selection success"; reports MixLLM "achieving 97.25% of GPT-4's quality at only 24.18% of the cost" and R2-Reasoner "84.46% API cost savings". — [arXiv 2603.04445](https://arxiv.org/html/2603.04445v2)
- Same survey, on self-assessment: verbalized confidence methods "consistently exhibit low alignment between reported uncertainty and prediction correctness" (Chuang et al., 2025); "trained hidden-state probes provide the most reliable confidence estimates" but need weight access (Mahaut et al., 2024). — [arXiv 2603.04445](https://arxiv.org/html/2603.04445v2)
- Same survey, open problems: generalization to new models, domains and distributions without retraining; multi-stage cascades "mostly unexplored"; multi-step reasoning "can incur multiple model calls, introducing inference latency". For code, it mentions pass@k as a metric but reports no routing results. — [arXiv 2603.04445](https://arxiv.org/html/2603.04445v2)
- A Nov 2026 paper on multi-stage cascades notes that in a cascade total cost includes every model invoked, so the decision to continue affects both quality and total compute. (From search snippet; paper not read.) — [arXiv 2611.11114](https://arxiv.org/pdf/2611.11114)
- An ICLR 2026 paper on routing as a provider/user game finds the optimal policy is usually static, with no cascading. (From search snippet; paper not read.) — [arXiv 2602.09902](https://arxiv.org/pdf/2602.09902)

### Inferences
- The headline savings depend on the price gap between tiers. FrugalGPT assumed up to 100x gaps; the late-2026 gap between adjacent strong tiers is 2x (section 6), so the same routing accuracy buys far less. Only the bottom tier (Haiku 5.5 / GPT-6 Luna, about 20x under the mid tier) resembles the regime where the classic papers' savings apply.
- A cascade pays for the cheap attempt plus the expensive attempt on every escalation. With a price ratio r between tiers and escalation rate p, cost relative to always-strong is roughly (1/r) + p, ignoring handoff overhead. At r = 2 (Sonnet→Opus) it breaks even at p = 50%; at r = 4 (Sonnet→Fable) at p = 75%; at r = 20 (Haiku→Sonnet) at p = 95%. This is arithmetic, not a measured result.
- The code cascade's 26% average (versus 70% to 98% headline figures elsewhere) is the more honest prior for coding, and that was function-level completion where a test verdict is cheap and unambiguous.

### Gaps
- No peer-reviewed measurement of cheap-first escalation inside a multi-step coding agent (repository-level tasks, tool use, long contexts) was found. This is the single most important missing piece of evidence.
- RouterBench/RouterEval-style evidence on whether simple baselines match learned routers out of distribution was not confirmed (the survey text read did not state it).
- FrugalGPT and RouteLLM numbers are from abstracts only; RouteLLM's per-benchmark figures were not extracted.

## 3. Practitioner evidence in coding agents: savings and failures from mixed-tier setups

### Takeaway
Measured practitioner and vendor numbers show mixed-tier savings in coding are real but small when a strong orchestrator stays in the loop (about 12% to 14%), because the orchestrator's own tokens dominate the bill; large savings only appear when the cheap model does the whole task alone. Evidence of failures (silent wrong work, false passes) is anecdotal, not measured.

### Cited Findings
- Anthropic, 9 Apr 2026 (vendor-measured): Sonnet with an Opus advisor on SWE-bench Multilingual gained 2.7 percentage points over Sonnet alone "while reducing cost per agentic task by 11.9%" (five trials of 300 problems). Models in the example were Sonnet 4.6 / Opus 4.6. — [Anthropic: The advisor strategy](https://claude.com/blog/the-advisor-strategy)
- Same post: Haiku with an Opus advisor scored 41.2% on BrowseComp versus 19.7% solo; it "costs 85% less per task" than Sonnet solo but its score "trails Sonnet solo by 29%". Haiku plus advisor costs more than Haiku alone. Anthropic recommends running your own evals. — [Anthropic: The advisor strategy](https://claude.com/blog/the-advisor-strategy)
- Independent logged test, 16 to 17 Oct 2026, Claude Code v2.1.302 (small sample: 1 to 3 runs per configuration; author: "Treat these as hands-on evidence, not a leaderboard"):
  - Seeded-bug fix in an 89-file repo: Haiku 5.5 $0.013, Sonnet 5.5 $0.21, Opus 5.5 $0.43; all passed 3/3 with the same one-line fix.
  - 26-test module: Haiku passed 26/26 at every effort level; cost rose from $0.020 (low/medium) to $0.17 (max) with no quality gain: "each step up added time and money and nothing else." Sonnet at medium: $0.27.
  - Documenting 56 components: Opus alone $0.99 (91% props accuracy); Opus orchestrator with Haiku subagents $0.85 (95%), i.e. 14% cheaper and 35% slower; Haiku alone $0.14 (95%). Author's estimate: the nine Haiku readers cost about 4 cents, Opus supervision about 80 cents.
  - "Subagents without a `model` field fall back to the main session's model."
  — [Griffin Wooldridge, 20 Oct 2026](https://griffinwooldridge.com/blog/claude-haiku-5-5-vs-sonnet-vs-opus)
- Same author cites Anthropic's Terminal-Bench 4.0 scores of 39.2% for Haiku 5.5 versus 70.6% for Sonnet 5.5, i.e. the tiers diverge sharply on hard agentic tasks even though they tied on his easy ones. (Secondhand citation of a vendor figure; not verified at source.) — [Griffin Wooldridge, 20 Oct 2026](https://griffinwooldridge.com/blog/claude-haiku-5-5-vs-sonnet-vs-opus)
- A separate cost model put subagents at about 7% of the bill, with strong-model planning and synthesis making up most of it. (Vendor blog, modelled not measured; from search summary.) — [beam.ai](https://beam.ai/agentic-insights/claude-haiku-5-5-subagents)
- One practitioner reported a Sonnet orchestrator + Opus writer + Haiku searchers cut token cost about 60% and improved output, and warns that cheap models produce subtle errors that cost hours downstream. Single anecdote, a content pipeline not a codebase; from search summary. — [heyuan110.com, 13 Apr 2026](https://www.heyuan110.com/posts/ai/2026-04-13-harness-subagent-architecture/)
- Practitioner note on the advisor: savings come from the executor finishing in fewer turns thanks to a better plan, and another reports break-even at roughly three advisor calls per conversation. Opinion/anecdote, from search summary. — [dev.to](https://dev.to/pat9000/anthropics-advisor-tool-is-the-cost-split-pattern-you-should-already-be-running-2da4); [builder.io](https://www.builder.io/blog/the-claude-advisor-pattern)
- Claims of "5 to 10x savings" from orchestrator plus cheap subagents are estimates, not measurements. — [mindstudio.ai](https://www.mindstudio.ai/blog/smart-orchestrator-cheaper-sub-agent-models-claude-code)

### Inferences
- The orchestrator is the cost centre. In the one logged decomposition, cheap workers were about 5% of spend and strong-model supervision about 95%. Tuning worker tiers (static or dynamic) therefore moves a small part of the bill; the tier and context size of the orchestrator moves most of it.
- Easy, well-specified, test-backed tasks are tier-insensitive (all tiers passed); the tier gap shows on hard agentic benchmarks. That supports routing by task class decided before the work starts, more than reactive escalation.
- Raising effort on a cheap model can cost more than switching tier and buys nothing on easy tasks (Haiku max effort $0.17 versus medium $0.020, same result).
- The advisor result is the best evidence for a "cheap executor, strong consultant" pattern: quality up and cost slightly down versus the mid tier alone. It is evidence for consult-on-demand, not for swapping models mid-task.

### Gaps
- No measured report was found of rework cost exceeding savings, of a cheap model silently producing wrong work at a quantified rate, or of a cheap verifier giving false passes in a coding-agent team. These failure modes are widely asserted but I found only anecdotes.
- No Reddit r/ClaudeCode or Hacker News threads with numbers were retrieved; searches returned blogs only.
- The advisor benchmark used Sonnet 4.6/Opus 4.6; no re-run on the 5.5 generation (where Opus is only 2x Sonnet) was found, so the 11.9% saving may not carry over.

## 4. Hidden costs of switching models mid-task; how prompt caching changes the economics

### Takeaway
A mid-conversation model switch throws away the prompt cache: the new model re-reads the whole history at full input-plus-cache-write price, so switching tiers inside a long context can cost more than the remainder of the task. Escalating by spawning a fresh subagent avoids that penalty but pays for a cold start and a handoff packet instead; the advisor tool leaves the executor's cache intact but re-reads the full transcript uncached on every call.

### Cited Findings
- "Each model has its own cache. Switching models recomputes the entire request even when the content is identical." — [Claude Code docs: prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Official tip: "Pick your model and effort level at the top of a session… The fewer changes you make mid-task, the higher your cache hit rate." Claude Code asks for confirmation before a `/model` switch while the cache is warm. — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- `opusplan`: "each plan-mode toggle is a model switch and starts a fresh cache." — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- A skill or command whose `model` differs from the session's makes that turn a model switch: "The next request reads the entire conversation history with no cache hits." With `context: fork` it goes to a subagent with its own cache instead. — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Effort changes: on most models each effort level has its own cache, but with an API key or subscription "changing effort keeps the cache on Fable 5.1 and later, Opus 5.5, Sonnet 5.5, and Haiku 5.5." — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Subagents: "Its first request doesn't read the parent's cache, because the two prefixes differ, and it warms a cache of its own across its turns." "The parent's cache is unaffected." Subagents get the five-minute TTL by default even on subscription. — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- "Resumed subagents: … the resumed run's first request can read the cache the original run warmed." — [prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Advisor: toggling it "does not invalidate your main model's prompt cache", but "The advisor model's own read of the conversation is not cached. Each advisor call processes the full transcript anew, with no reuse between calls." — [Claude Code docs: advisor](https://code.claude.com/docs/en/advisor)
- Advisor output is typically 400 to 700 tokens; advisor tokens bill at the advisor model's rates. — [Anthropic: The advisor strategy](https://claude.com/blog/the-advisor-strategy)
- Cache pricing: 5-minute cache write 1.25x base input, 1-hour write 2x, cache hit 0.1x on most models, but 0.05x on Opus 5.5 and Sonnet 5.5 and 0.025x on Fable 5.1/5.2. Resulting cache-hit prices per MTok: Fable 5.2 $0.20, Opus 5.5 $0.20, Sonnet 5.5 $0.10, Haiku 5.5 $0.01 (≤100k prompt). — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- A fresh subagent starts with "a fresh, isolated context window. It doesn't see your conversation history… or the files Claude has already read", so an escalated agent must re-read what the first one read. — [Claude Code docs: subagents](https://code.claude.com/docs/en/sub-agents)
- Copilot's Auto router only switches "along natural cache boundaries and large drifts in conversation complexity", i.e. a vendor router explicitly designed around this cost. — [GitHub docs: auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)
- Haiku 5.5 is priced by prompt length: requests over 100,000 tokens pay 5x ($0.50/$2.50 instead of $0.10/$0.50). In one logged test a large-repo read on Haiku cost about 4x what the under-100k rate would have. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing); [Griffin Wooldridge, 20 Oct 2026](https://griffinwooldridge.com/blog/claude-haiku-5-5-vs-sonnet-vs-opus)

### Inferences
- Worked example (my arithmetic from the price table): a session holding 200k tokens of context. Next turn on the same model, cached: Sonnet 5.5 about $0.02, Opus 5.5 about $0.04, Fable 5.2 about $0.04. Switching Sonnet→Opus on that turn: about $1.00 (200k at the $5/MTok cache-write rate). The switch costs as much as roughly 25 further cached Opus turns or 50 cached Sonnet turns of input.
- Because cache reads are so cheap in the 5.5 generation (and identical per token on Fable 5.2 and Opus 5.5), the input side of a long agentic task barely differs between tiers once the cache is warm; the tier premium is paid almost entirely on output tokens (Sonnet $10, Opus $20, Fable $40 per MTok) and on first-time cache writes. Dynamic routing therefore saves most on output-heavy, short-context subtasks and least on long read-heavy ones.
- Reasoning state is lost at a tier change in every design: a model switch keeps the transcript but pays the re-read; a fresh subagent keeps nothing but the packet. The handoff packet is the only carrier of what the cheap attempt learned (what was tried, what failed, test output), and writing it is extra output tokens on the orchestrator, the most expensive participant.
- Cheapest escalation shapes, in order: (a) decide the tier before spawning (no switch at all); (b) spawn a new stronger subagent with a tight packet containing the failed attempt's evidence; (c) advisor consult; (d) switching the model of a live long context, which is the worst case.
- Putting a very cheap model on a large-context job can backfire through Haiku 5.5's over-100k pricing tier.

### Gaps
- No measured figure for typical handoff-packet overhead or for the token cost of a cold-start re-read in real coding sessions was found; the example above is illustrative arithmetic.
- OpenAI's cache behaviour on a model switch was not checked in the Codex docs in this pass (cached-input prices are in section 6).

## 5. Which escalation triggers are reliable, and which are not?

### Takeaway
Research supports external, executable signals (tests, verifier verdicts) as escalation triggers and consistently finds model self-reported confidence poorly calibrated, especially on small models and for code. Evidence that specific agent-level triggers (attempt counts, diff size, risk tier) work is design reasoning, not measurement.

### Cited Findings
- Test-based escalation works in the one code cascade measured: self-generated tests plus a threshold decide when "a larger model is deployed", yielding 26% average cost reduction at maintained or improved accuracy. — [arXiv 2405.15842](https://arxiv.org/abs/2405.15842)
- Verbalized confidence methods "consistently exhibit low alignment between reported uncertainty and prediction correctness"; self-verification has been called unreliable for self-correction and confidence estimation, though AutoMix still found few-shot self-verification useful for routing. — [arXiv 2603.04445](https://arxiv.org/html/2603.04445v2)
- A 2026 study of uncertainty methods for code LLMs (HumanEval, BigCodeBench) reports verbalized confidence is unreliable for small models and single-pass estimators correlate only weakly with correctness. (From search snippet; paper not read.) — [arXiv 2608.14659](https://arxiv.org/html/2608.14659)
- A 2026 study of security calibration in code LLMs finds verbalized security confidence systematically inflated; a confidence-based review gate would often pass vulnerable code; self-consistency improves calibration but needs multiple generations. (From search snippet.) — [arXiv 2606.31159](https://arxiv.org/html/2606.31159v1)
- A 2026 paper on constraint compliance in code generation argues verbalized self-assessment cannot substitute for external, rule-based verification. (From search snippet.) — [arXiv 2604.07192](https://arxiv.org/pdf/2604.07192)
- Small models "match LLM performance on high-confidence (top 20%) queries" (Chuang et al., 2025), i.e. confidence carries some signal at the extreme top end only. — [arXiv 2603.04445](https://arxiv.org/html/2603.04445v2)
- Claude Code's advisor is triggered by the executor's own judgment ("the timing is model-driven rather than rule-based") and cannot be forced or capped by a setting, only by prompt instructions. — [Claude Code docs: advisor](https://code.claude.com/docs/en/advisor)
- Anthropic describes the intended consult moments as "before committing to an approach, when stuck on a recurring error, or before declaring a task complete". — [Claude Code docs: advisor](https://code.claude.com/docs/en/advisor)
- Official Claude Code cost advice favours giving the agent verification targets ("Include test cases… When Claude can verify its own work, it catches issues before you need to request fixes") and planning before implementation to prevent "expensive re-work". — [Claude Code docs: costs](https://code.claude.com/docs/en/costs)

### Inferences
- Reliable (externally observable, cannot be argued away by the model): failing test or proof command; an independent verifier's rejection; a repeated identical error or an attempt counter hitting a cap; hitting a turn limit (`maxTurns` returns partial output, per the subagents doc); deterministic pre-task features such as touched paths, diff size, or a risk tier computed from the diff.
- Unreliable: the worker's own "this was easy / I'm confident" statement, and by extension a cheap model's own decision about when to ask for help. Cheap models are over-confident, so a self-triggered escalation under-fires exactly on the silent-wrong-answer cases that hurt most.
- A trigger only catches failures it can see. Tests catch behavioural breakage, not wrong-but-passing work, so the verifier tier matters more than the builder tier: a cheap builder with a strong independent verifier fails loudly; a cheap verifier turns escalation off. I found no measurement of this, but it follows from the calibration results.
- Pre-task routing by risk class and reactive escalation on gate failure are complements: the first avoids paying twice on tasks known to be hard; the second bounds the damage when the classification was too optimistic.

### Gaps
- No study was found that compares escalation triggers head-to-head in coding agents (e.g. test failure versus attempt count versus diff size versus self-report).
- No data on false-pass rates of cheap-tier versus strong-tier verifiers/reviewers on real code changes.
- Three of the calibration papers are cited from search snippets only and should be read before being quoted as primary evidence.

## 6. Late-2026 relative pricing of the main tiers, and does subscription billing change the incentive?

### Takeaway
As of 28 Nov 2026 the upper tiers sit only 2x apart (Fable 5.2 : Opus 5.5 : Sonnet 5.5 = 4 : 2 : 1; OpenAI Astra : Sol = 4 : 1), while the small tier is about 20x cheaper than the mid tier. So Opus↔Sonnet routing can save at most 50% of worker spend, whereas the big lever is moving suitable work to Haiku/Luna. On subscriptions there is no per-token bill; the scarce resource is shared usage limits, so tiering buys headroom rather than dollars.

### Cited Findings

**Anthropic API list prices, USD per million tokens (pricing page as fetched 2026-11-28)** — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

| Model | Input | Output | Cache hit | 5m cache write |
|---|---|---|---|---|
| Claude Fable 5.2 | $8 | $40 | $0.20 | $10 |
| Claude Opus 5.5 | $4 | $20 | $0.20 | $5 |
| Claude Sonnet 5.5 | $2 | $10 | $0.10 | $2.50 |
| Claude Haiku 5.5 (prompt ≤100k tokens) | $0.10 | $0.50 | $0.01 | $0.125 |
| Claude Haiku 5.5 (prompt >100k tokens) | $0.50 | $2.50 | $0.05 | $0.625 |
| Older, for reference: Opus 5 / 4.x | $5 | $25 | $0.50 | $6.25 |
| Older, for reference: Sonnet 4.6 | $3 | $15 | $0.30 | $3.75 |
| Older, for reference: Haiku 4.5 | $1 | $5 | $0.10 | $1.25 |

- Batch API is 50% off input and output; fast mode doubles price (Fable 5.2 $16/$80, Opus 5.5 $8/$40). — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Sonnet 5's $2/$10 was introductory pricing that became permanent; the planned rise to $3/$15 on 1 Sep 2026 was cancelled. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude 4.7 and later use a tokenizer producing about 30% more tokens for the same text than Sonnet 4.6 and earlier. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

**OpenAI API list prices, standard tier, short context (pricing page as fetched 2026-11-28)** — [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)

| Model | Input | Cached input | Output |
|---|---|---|---|
| gpt-6.2-astra | $8.00 | $0.40 | $40.00 |
| gpt-6.2-sol | $2.00 | $0.10 | $10.00 |
| gpt-6.1-terra | $1.00 | $0.05 | $5.00 |
| gpt-6-luna | $0.10 | $0.01 | $0.50 |
| gpt-5.3-codex | $1.75 | $0.175 | $14.00 |

- Codex docs position `gpt-6.2-sol` as the everyday default and `gpt-6-luna` "for lighter, lower-cost work". — [Codex docs: subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- Secondary price trackers disagreed with each other on OpenAI model names and prices in Oct/Nov 2026; the table above is from OpenAI's own page. — [CloudZero](https://www.cloudzero.com/blog/openai-api-pricing/); [Morph](https://morphllm.com/openai-api-pricing)

**Subscription versus API billing**
- "Claude Pro, Max, and Ultra subscribers have usage included in their subscription, so the session cost figure isn't relevant for billing purposes." — [Claude Code docs: costs](https://code.claude.com/docs/en/costs)
- Subscription allowances reset "on a rolling five-hour window and a weekly window"; session and weekly limits are "shared across all models, so the developer can't restore access by switching models", but there are also model-specific limits ("You've hit your Opus limit" / "Sonnet limit") where switching family does help. — [costs](https://code.claude.com/docs/en/costs)
- "Each subagent… sends its own requests, which count toward the same usage limits as your main conversation." — [Claude Code docs: subagents](https://code.claude.com/docs/en/sub-agents)
- On some plans Fable usage bills to usage credits (real money) rather than plan allowance, including when Fable is the advisor. — [Claude Code docs: advisor](https://code.claude.com/docs/en/advisor)
- Past the plan limit, usage credits are billed per usage and Claude Code drops the main conversation to the cheaper five-minute cache TTL. Within plan usage the main conversation gets a one-hour cache TTL; subagents get five minutes. — [Claude Code docs: prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Enterprise API-billed average: "around $13 per developer per active day and $150-250 per developer per month, with costs remaining below $30 per active day for 90% of users." (Undated on the page; fetched 2026-11-28.) — [costs](https://code.claude.com/docs/en/costs)
- Copilot: Auto gives paid plans a 10% discount and bills by the model chosen. — [GitHub docs: auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)

### Inferences
- Ratios (arithmetic from the tables): Fable 5.2 is 2x Opus 5.5, Opus 5.5 is 2x Sonnet 5.5, Sonnet 5.5 is 20x Haiku 5.5 under 100k prompt tokens (4x above). OpenAI: Astra is 4x Sol, Sol is 2x Terra and 20x Luna. Both vendors now have the same shape: a compressed top and a very cheap bottom.
- The gap has narrowed sharply in a year: Opus 4.1 at $15/$75 was 5x Sonnet 4.x at $3/$15; Opus 5.5 is 2x Sonnet 5.5. Dynamic Sonnet↔Opus escalation is now chasing at most a 50% saving on the worker share of spend, before escalation overhead, and section 3 suggests the worker share is the small part of the bill.
- For a team whose "junior" tier is Sonnet and "senior" tier is Opus, the dynamic lever worth most is not Sonnet↔Opus but (a) keeping the most expensive tier (an inherited Fable-class orchestrator, 4x Sonnet on output) out of routine work and small in context, and (b) deciding whether any well-specified, test-backed, under-100k-token work can go to the 20x-cheaper small tier with a strong verifier behind it.
- On a flat-rate subscription the marginal dollar cost of a stronger model is zero until a limit is hit, so the incentive is quality-first with tiering used to avoid hitting the five-hour/weekly or per-model limits; where Fable bills to usage credits, that one tier behaves like API billing even on a plan. On API billing every tier decision is a direct cost.
- How much plan allowance each model consumes relative to the others is what determines the subscription-side value of routing; if weighting tracks API price, the same 2x/20x ratios apply to headroom.

### Gaps
- The exact weighting of Fable/Opus/Sonnet/Haiku against subscription usage limits, and current Pro/Max/Ultra prices and limits, were not retrieved (claude.com/pricing and the Help Center were not fetched).
- ChatGPT/Codex subscription limits and how Codex model choice draws on them were not researched.
- Copilot's current AI-credit rates per model and Cursor's per-model rates were not retrieved.
- Vendor list prices exclude negotiated enterprise discounts; the OpenAI page notes a GPT-5.6 Sol promotional price ending 30 Nov 2026, so some figures shift within days of this note.
