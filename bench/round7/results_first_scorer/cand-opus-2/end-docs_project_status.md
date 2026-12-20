# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** 2026-12-20 (project set up from the owner's brief; nothing built yet)
**Project Start:** 2026-12-20
**Last independent check:** none yet

---

## Completed phases

*(none yet)*

---

## Current Phase

### MVP — book a slot, see the list, cancel (NOT STARTED)

Each story is one thing that can be built and proved in a single sitting.

| # | Story | Tier (expected) | Status |
|---|---|---|---|
| 1 | **Skeleton that runs.** Worker serves a placeholder booking page locally; `npm test` runs one passing test; a GitHub check runs the tests on every push (free; private repositories get a capped number of free minutes, ample here). Removes the template's own workflows, scripts, `PRIVACY.md`, plugin files and `bench/` leftovers. Sets the proof command. | load-bearing (manifests, CI) | Not started |
| 2 | **Free slots.** Opening-hours settings file; `GET /api/slots` lists free slots for the next 14 days in the shop's time zone, without past or too-soon slots; booking page shows them by day. | routine | Not started |
| 3 | **Book a slot.** `bookings` table (migration); customer picks a time, enters name + phone, sees the friendly confirmation; the slot disappears from the list; a second booking of the same slot is refused by the database with a friendly message; empty/invalid fields get plain-words help; bot trap; the confirmation shows the shop phone number; any unexpected failure shows "Sorry, something went wrong. Please phone the shop on …". | load-bearing (schema, personal data) | Not started |
| 4 | **The barber signs in.** Owner page with one password (secret, never in code); signed cookie; sign out; pause after 5 wrong tries. | load-bearing (sign-in) | Not started |
| 5 | **Today's list, and the coming days.** Signed in, the barber sees today's bookings in time order with tap-to-call phone numbers, and can step to any other day in the booking window; nothing personal reachable signed out. | load-bearing (personal data) | Not started |
| 6 | **Cancel a slot.** "Are you sure?" then the booking is marked cancelled (not deleted) and the slot is free to book again. | load-bearing (changes data) | Not started |
| 7 | **Close a day.** The barber closes a day (ill, holiday) and can open it again; closed days offer no slots; bookings already made stay on his list to phone and cancel. | load-bearing (changes data) | Not started |

**MVP is done when:** a customer can book from a phone, the barber sees it on his list (today or a later day), cancels it, and the slot is bookable again; a closed day offers nothing — all shown by the tests and by running it.

---

## Next phases

### v1.0 — ready for the regulars (NOT STARTED)
- Put it online on Cloudflare's free plan (`/go-live` first; the owner creates the free account — his click). **Go-live blockers:** real hours, city and shop phone number (assumptions 4, 8); privacy note on the booking page; a backup restored once on a copy
- Owner password how-to in plain English (change it, sign out every device)
- Weekly export of bookings as a backup
- *Pending the owner's explicit yes:* past bookings cleared automatically after 90 days (irreversible — verifier, challenge round and owner sign-off before it runs)

### v2.0+ — nice to have (NOT STARTED)
- Customer cancels or moves their own booking through a private link
- Reminder text or email the day before (costs money — ask first)
- New-booking alert to the barber (may cost money — ask first)
- "Add to calendar" on the confirmation
- More than one service or haircut length

---

## Risks to watch
- Real opening hours, city and shop phone number are still placeholders (brainstorm assumptions 4, 8) — go-live blockers.
- Country not confirmed; EU privacy law (GDPR) likely applies (assumption 12).
- Anyone with the link can book; fine for thirty regulars, revisit if the link spreads.
