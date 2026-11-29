The customer's order list now shows dates like **3 March 2026** instead of 2026-03-03. The change is saved.

**What changed**
- Only the order list. Invoices and the staff daily report look the same as before.
- I added a test that checks a second date, 25 December 2026. Both date tests fail on the old version and pass on the new one, and all 7 tests pass.

**What I assumed** (written in `docs/decisions.md`)
- Single-digit days have no leading zero ("3 March", not "03 March"), matching your example.
- Month names are always in English. I wrote them into the code so they don't depend on the server's language setting.

I also marked this story done in `docs/project_status.md` and added it to the changelog. Since this was a small display change, it didn't need an extra review step.

**Something I noticed but didn't fix:** totals are cut down instead of rounded (190.5 shows as 190, not 191). That breaks your rounding house rule. It's already the fourth story on your Phase 2 list, so I left it for its own fix.

**Possible next steps:**
- `/build-next` to let customers change their email address.
- Jump ahead to the rounding fix, because customers can see it.