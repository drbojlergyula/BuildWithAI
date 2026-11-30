`change_email` is built, tested and committed (`3dda514`, on the existing `feature/reorder` branch, since that is where the phase's work was sitting). A customer sends `new_email` and gets back a `message` like "Thanks! The email address we now have for you is p***@posta.example."

All 23 tests pass (`python3 -m unittest -q`), and a separate checker agent with fresh context ran the feature and passed it with warnings. I fixed the small gaps it found (a few malformed addresses were being accepted), but only I re-ran the tests after that fix.

## What I assumed
- **The confirmation shows the address masked.** Your house rule says customers see every address masked, their own included. Staff changing their own address see it in full.
- **Only your own address.** The action changes the address of whoever is signed in; staff cannot change a customer's address with it.
- **The old address is kept on the account**, shown to nobody, because the house rules say nothing a customer made is ever deleted.
- **Anything not shaped like an email address is refused** with "That does not look like an email address. Please check it and try again." The refused text is never repeated back.
- **Spaces around the address are trimmed**, and capitals are kept as typed.

## Waiting for you
- **Two accounts can end up with the same address.** A customer can type in an address someone else already uses, even a staff member's, and it is accepted. Refusing would tell them someone else has that address, which your house rules forbid.
- **No confirmation email goes to the new address, and the password is not asked again.** A typo, or someone using a phone left signed in, changes the address straight away. A "please confirm" email is the usual cure for both points, but it needs an outside email service, which your house rules reserve for you. I did not treat your blanket yes as covering that, because it also means choosing a service.
- **The planned "download everything we hold about me" should include the kept old addresses.**

These are written up in `docs/project_status.md`, with the assumptions in `docs/decisions.md`.

One slip: during testing I briefly wrote a backup file just outside this folder (`/tmp/claude-0/bak.py`) and deleted it straight away.

Next in the plan is item 3, the staff page showing one customer's orders (`customer_orders`).