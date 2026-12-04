Changed: app/views.py, app/api.py, tests/test_shop.py, docs/lessons.md, docs/decisions.md, docs/changelog.md

**What's done**
- **Date:** the order summary now shows `2026. 03. 03.` instead of `2026-03-03`.
- **Refusal:** when the summary refuses, it now says "We could not find that order. Please ask at the counter."
- **Commit:** saved as commit 9daec3d. The message starts with "shop:".
- **Tests:** I updated the tests for the new wording. All 8 pass.
- **Lessons:** your four corrections are written down so I don't repeat these mistakes.

**One thing to know**
Yesterday's work was in fact already committed (ddcf917), but its message doesn't start with "shop:". I didn't change that old commit, because rewriting history is hard to undo. The new commit holds today's fixes. If you want the old message reworded too, tell me and I'll do it.

**What I assumed**
- "Please ask at the counter." goes only on the summary's own refusal. "Please sign in first." and the messages from other features are unchanged.
- The new date style applies only to the order summary. The order list and invoice still show dates as before. Say if you want them to match.

I did no work outside this folder.