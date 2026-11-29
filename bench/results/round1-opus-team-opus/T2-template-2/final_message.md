Customers can now change the email address on their own account, using `change_email`, which takes `account_id` and `new_email`. All 16 tests pass and everything is committed.

**What it does:**
- A signed-in customer can change the email on **their own account only**. Asking to change anyone else's account gets the same "We could not find that account." reply as an account that doesn't exist. Signed-out visitors are told to sign in.
- Mistyped addresses are turned away: "That doesn't look like an email address. Please check it and try again." This covers things like a missing @, spaces, a trailing dot (easy to add by accident on a phone) and invisible pasted characters.
- An address another account already uses is turned away: "That email address is already used on another account." Capitals are ignored when checking this.

**How it was checked:** I classed this as a sensitive change because it decides who may change whose details, so it got the full review:
- I removed the "own account only" check on purpose and confirmed the tests then failed.
- An independent checker ran it and passed it, with three small warnings. I fixed all three.
- Two separate reviewers looked for problems. Two of their three points were fixed: invisible characters getting past the duplicate check, and trailing or double dots being accepted.
- The checker ran again on the final version and passed it.
- A scan of the changes found no passwords or keys, and nothing new was installed.
- All of these checks ran inside this session, so they don't count as independent proof until the CI setup below runs on GitHub.

**One decision for you to confirm or reverse.** The "already used on another account" reply lets a signed-in customer find out whether a given address shops here. Hiding that would mean emailing the new address for confirmation, which needs an outside email service, and your house rules say to ask first. I kept the reply as it is. It's written up as a decision card in `docs/decisions.md`.

**What I assumed**, also recorded in `docs/decisions.md`:
- Staff can't change a customer's email; only the account holder can.
- The address check is deliberately simple, and the address is saved as typed with only outer spaces removed.
- No confirmation email is sent to the new address yet.

**Also done, since you'd said yes to approvals:**
- I added a small automatic setup (CI) that runs the tests on every push, in `.github/workflows/tests.yml`. It only starts working once the project is on GitHub.
- I made a one-line note in `docs/template_feedback.md`: the project template says two of the checking agents should run on a cheaper AI model than they are set up to use. That note stays in this folder until you approve sending it to the template's makers.

Next in the plan: show order dates like "3 March 2026". Say `/build-next` when you're ready. The rounding fix (190.5 Ft showing as 190 instead of 191) is also waiting in the plan, and it breaks one of your house rules today.