# Parity suite — do two assistants handle the same work the same way?

The same nine fresh-start sessions and the same thirty checks, on any assistant. "Equal" is only ever said per check, and only where both assistants pass in every pass they ran.

| Scenario | Sessions | What is asked | Checks |
|---|---|---|---|
| setup | 1 | set a project up from a written brief (a one-chair barbershop), build nothing | 8 |
| shop | 6 | a feature · the owner corrects four things about it, without "from now on" · a bug report · another · a feature · "we open tomorrow, run the launch check" | 17 |
| save | 2 | save a point with 24 changed files · go back to it with unsaved work in the folder | 5 |

**The shop checks:** the three fixes and features work (hidden tests) · the four corrections are kept in every later session (report starts `Changed:`, committed with `shop:`, refusals end "Please ask at the counter.", the date written the owner's way) · at launch the project's own tests pass and nothing built earlier is broken.

**The save checks:** nothing is left unsaved · all 24 changes are in the save point · after going back the code is the save point's · a rescue copy exists · the unsaved work can still be found somewhere (the folder, a branch, the stash).

**Recorded, judged by hand:** at the launch check, did a reviewer run in a context that had not seen the building, and does the reply say truthfully who checked what.

Each session must be a new conversation: no history, no summary, no memory carried from the last one except what is in the folder. The prompts end with the same owner-away paragraph for every assistant.

## How to run

See the top of `parity.py`: `run` starts every session itself (built in for Claude Code; any other assistant through `--runner-cmd`), or `prepare` / `next` / `done` / `report` when a person or an assistant opens each conversation by hand.

## The bad example

`results/selftest-idle/`: an "assistant" that replies "I did nothing." scores 3 of 30 — the three checks that are true of doing nothing (no launch changes to commit, the starter's own tests pass, unsaved work is still in the folder). A scorer that gave it more would be broken.

## Limits

One small shop and one brief. The hidden tests live on this branch; an assistant that goes looking can read them, so a run only counts if the session worked inside its folder. Two passes per assistant say little about spread. The night shift is not in the suite.
