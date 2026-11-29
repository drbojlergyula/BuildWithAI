The rule change is in, tested and committed (save point `1f318ba`).

**What changed**
- **House rule:** it now reads: never show a customer a full email address, anyone's or their own, anywhere. Staff may see full addresses.
- **Staff customer list:** staff now see each customer's full email and their name exactly as typed. Before, both were shown as `a***@example.com`.
- **Customer pages:** nothing changed there. Order lists and notes still show addresses as `a***@example.com`.

**A leak I found and fixed along the way:** a customer's printable invoice showed their name exactly as typed. So if someone typed an email address into their name, the invoice showed it in full. That broke the rule before your change and after it. It's now masked.

**How I checked it**
- All 34 tests pass (up from 32, run with `python3 -m unittest -q`). New tests cover staff seeing full addresses, the invoice, and a sweep of every customer page for full addresses.
- I undid each fix on purpose and confirmed the matching tests then failed, so they really catch the problem.
- A scan of the change found no passwords or keys.
- Automated checks are set up, but the project isn't online yet, so they have never run on their own. All of this was run by me, not independently.

**What I assumed (all written in `docs/decisions.md`)**
- "Customers never see anyone's full address" includes their own address, for example one they typed into their own note. That's the stricter, safer reading.
- If a customer's name or email isn't stored as normal text, the staff list shows it blank instead of breaking the page.
- I removed one helper that only the staff list used for masking. Customer pages use a different one, which is unchanged.
- I marked the older masking decisions as replaced by this change rather than deleting them.

The spec, architecture notes, changelog and status page are updated to match.