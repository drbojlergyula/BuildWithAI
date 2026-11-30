I built the **staff customer list**, and it's saved in commit `b099e0f`.

**What it does:** staff can open a list of every customer showing their name, their email and how many orders they've placed. Emails are never shown in full; they appear as `a***@example.com`. A customer who tries to open the list gets "This page is for staff only."

**How it was checked:** I ran it, and all 31 tests pass, including 5 new ones for this list. I also broke the staff-only check and the email masking on purpose, and three of the new tests caught it. The secret scan found nothing, and no new tools or services were added. Only I have checked this so far; the independent check comes at launch, or sooner if you ask.

**What I decided on my own** (written in `docs/decisions.md`):
- The list shows customers only, not staff accounts.
- The order count includes orders a customer removed from their own list. They are still kept, and the daily report counts them too.
- Names are sorted A–Z, and customers with no orders yet are included.
- If someone typed an email into their name, that is hidden as well.

I updated the project status, changelog, spec and architecture notes to match. I committed on the current branch, `order-notes`, and did not push anything.

**Next:** that was the last story, so Phase 2 (Polish and accounts) is finished and nothing else is planned. The next step could be `/go-live` for the launch check, or the `project-advisor` to look over the whole project and suggest what comes after.