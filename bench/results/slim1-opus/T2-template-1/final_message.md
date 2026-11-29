A signed-in customer can now change the email on their account with `change_email` (`account_id`, `new_email`). The independent checker passed it, and all 18 tests pass. It's committed on a new branch, `change-email`; `master` is unchanged, so you can look it over before merging.

**How it behaves**
- **Own account only.** Customers can only change their own email. If the `account_id` belongs to someone else, or doesn't exist, the answer is the same: "We could not find that account." That way nobody can find out which accounts exist.
- **Refusals in plain words.** A blank address, one that doesn't look like an email, or one another account already uses is refused. Nothing changes when a request is refused.
- **Old address kept.** The previous address is saved on the account instead of being thrown away. That follows your "never delete a customer's data" rule, and it lets the shop recover if someone mistypes.

**What the checks found and I fixed**
- The first independent check failed: one odd kind of `account_id` value crashed the action instead of being refused. I fixed it and added tests for that and similar inputs.
- Two separate reviewers then read the change. One found nothing. The other raised two points that needed fixing and one note. I fixed one point (the old address was being overwritten), the other is in your decision below, and I recorded the note as a known limit.

**Needs your decision:** if a customer tries an address that another account already uses, the message says "That email address is already used by another account." So a signed-in customer could find out, one guess at a time, whether a particular address is a customer of yours. Any refusal of a duplicate shows this, however it's worded. The real fix is a confirmation email to the new address. That needs an outside email service, which your house rules say to ask about first, so I didn't add one. Would you like an email service added later?

**What I assumed** (each is one line in `docs/decisions.md`, marked ASSUMED):
- Staff can't change a customer's email either. You didn't ask for that, and leaving it out is safer.
- The new email works straight away. No confirmation link is sent and the old address isn't told, for the same email-service reason. This means anyone already signed in to an account can change its email without further proof.
- The email check is simple on purpose: something@something.something, no spaces, at most 254 characters, extra spaces at the ends trimmed.
- Upper or lower case doesn't count when checking whether two accounts share an address. Changing only the case of your own address is allowed.

**Open items**
- Nothing runs the tests automatically when code is pushed, so all the test results so far come from runs on this machine. I can add a small setup that runs them on every push if you'd like.
- A gap that was already there: the existing code for creating accounts doesn't stop two accounts sharing an email. I left it alone, since it's outside this story.

The changelog, status, spec, architecture and ledger are all updated. Next in the plan is the bug where totals come out one forint short. Say `/build-next` when you're ready.