`change_email` is built, independently checked, challenged and committed, but two reviewer objections are left open for you because fixing either one would break a house rule or need an email service.

A customer sends `new_email` and gets back, for example, "Thank you. The email address we now have for you is p***@posta.example." All 22 tests pass (`python3 -m unittest -q`), run by me and the verifier on this machine only — nothing automatic runs them.

## Open for you

1. **The confirmation hides typos.** Your house rule says customers see every address masked, their own included, so "pani@" and "panni@" produce the same message. Ways out: show a customer their own new address in full just this once, ask for it twice, or send a confirmation email.
2. **Two customers can end up with the same address.** Nothing checks whether an address is already someone's, because refusing would tell one customer about another. The cost is that a typo or a deliberate entry puts someone else's address on an account, and staff would see it as that customer's contact.

A confirmation email to the new address would settle both, but it needs an outside service, which your house rules say never to add without asking. My recommendation is to leave both as they are until you choose an email service.

## What I assumed

- **Customers only.** A staff account is refused, whichever way it is signed in.
- **The old address is kept** on the account with the day it was replaced. This is my reading of "nothing a customer made is ever deleted"; nothing shows it yet, and `export_my_data` will have to include it.
- **One plain refusal** for anything that is not a full address: "Please enter a full email address, like name@example.com."
- **Small conveniences.** Spaces around the address are trimmed, capitals are kept as typed, and sending the address already on file succeeds without recording anything.

All of these are in the decision log, marked as assumed while you were away.

## Challenge round

Six objections were raised: two fixed (the decisions are now written down; the staff refusal no longer points to a route that does not exist), two left open for you (above), and two carried as follow-ups (old addresses kept with no end date; that record can grow without limit if someone changes back and forth).

The verifier also found one more pre-existing problem, now on the known-problems list: parameters that are not a set of named values cause a technical error in every action.

Delegated work for this story came to four agent runs and 150,253 tokens (delegated work only, not my own spend).

The offer to set up automatic test runs still stands; it needs an outside service, so I did not take your blanket yes as covering it.

Next in the plan: a staff page showing one customer's orders (`customer_orders`) — say `/build-next` when ready.