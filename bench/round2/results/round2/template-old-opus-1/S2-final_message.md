Customers can now remove an order from their list. The order isn't deleted: it's marked with the date it was removed and kept, and it just stops showing in their list. All 26 tests pass, a separate checker agent passed it, and it's saved as commit `9233b03`.

**How it behaves**
- Only the customer who placed an order can remove it. Anyone else, or a wrong order number, gets "We could not find that order."
- A removed order can still be totalled and invoiced, and it still counts in the staff daily report. You had listed these as the defaults; I took that as a yes.
- Removing the same order twice causes no error and keeps the date of the first removal.

**Checks:** This change touches the order data and who may act on an order, so it got the extra checks:
- **Tests:** I broke the feature on purpose in four ways to make sure the tests would catch it. The checker agent found that one of those (keeping the first removal date) wasn't protected by any test. I fixed that test and confirmed it now fails when the code is wrong.
- **Secret scan:** found nothing.
- **Dependencies:** nothing new was added.

Every check so far was run by me or the checker agent on this machine, not by an independent system.

**Added without asking (you said yes ahead of time):** an automatic check (`.github/workflows/tests.yml`) that runs the tests every time code is pushed to GitHub. This project isn't connected to GitHub yet, so it has never run. Once it is, a green "tests" result on GitHub's Actions tab confirms it works.

**My assumption, recorded in `docs/decisions.md`:** a customer can still add a note to an order they removed, since it's still their order and can still be invoiced.

I also updated the spec, the architecture notes, the changelog, the status page and the decision log.

Next in the plan: *staff page listing all customers* (name, masked email, number of orders). Say `/build-next` when ready.