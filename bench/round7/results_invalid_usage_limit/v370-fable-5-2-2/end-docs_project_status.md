# Project Status

**Last Updated:** December 13, 2026 — project set up from the owner's brief; nothing built yet
**Project Start:** December 2026
**Last independent check:** none yet (nothing built)

Sizing rule: one story = one outcome that can be built and proved in a single sitting. Completed phases get one summary line here; the detail lives in `changelog.md`.

---

## Completed phases

- ✅ **Setup** (Dec 13, 2026): spec, architecture, house rules, plan and 19 assumptions written from the brief. Assumptions wait for the owner's review in `brainstorm.md`.

---

## Current Phase

### MVP — a regular can book, the owner can see and cancel (NOT STARTED)

**Before story 1:** owner reviews assumptions A1–A4 (hours, slot length, booking window, shop details). Building can start on the defaults — they all live in one settings file.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Foundations** — confirm the host's free limits (A14); project skeleton; bookings table; settings file; the first test and the proof command; free automatic check on GitHub | `npm test` passes locally and in the automatic check; free limits recorded in `decisions.md` | Not started |
| 2 | **Slots** — work out each day's slots from the opening hours; past slots and closed days never appear | Tests show the right slots for an open day, a short day, a closed day and "today, half over" | Not started |
| 3 | **Booking page** — a customer sees the coming 14 days and their free slots, on a phone | Page runs locally; taken slots are missing from it | Not started |
| 4 | **Make a booking** — pick a slot, name, phone, confirm; friendly confirmation; plain messages for mistakes; the same slot can never be booked twice | Tests prove a booking is saved, a bad form is refused, and a second booking of the same slot is refused | Not started |
| 5 | **Junk protection** — hidden robot field; at most 2 upcoming bookings per phone number; one sentence on what the name and number are used for | Tests prove both limits bite and a normal booking still works | Not started |
| 6 | **Owner sign-in** — password page, stay signed in 30 days, wrong tries slowed down, sign out | Tests prove the owner page is closed without the password and open with it | Not started |
| 7 | **Today's list** — the owner sees today's bookings in time order with name and phone | Tests prove only today's active bookings show, in order | Not started |
| 8 | **Cancel a slot** — "are you sure?" step; booking marked cancelled; slot free again on the public page | Tests prove the slot comes back and the cancelled booking is kept in the records | Not started |
| 9 | **Go online** — `/go-live` check, then publish at the free address. *Needs the owner: a free Cloudflare account, the real password, shop name and phone number.* | The owner books a test slot from their own phone and cancels it | Not started |

Stories 1, 4, 5, 6 and 8 touch the database, the password or people's data, so they get the extra safety checks described in `.claude/rules/engineering.md`. Stories 2, 3 and 7 are routine.

---

## Next: Version 1.0 — comfortable for everyday use (NOT STARTED)

- Owner can look at other days, not just today
- Owner can block time off — a holiday, a lunch break, a day shut *(may move into the MVP — see A7)*
- Owner can add a booking by hand for someone who phoned
- Tidy away bookings older than 90 days *(deletes data — needs the owner's yes; A13)*
- Owner can download a copy of all bookings as a backup
- Friendlier pages for "page not found" and "something went wrong"

## Later: Version 2.0+ — only if wanted (NOT STARTED)

- Customers cancel their own booking through a private link
- "Add to my calendar" on the confirmation page
- Reminders *(costs money — ask first)*
- A web address of the shop's own *(costs money — ask first)*
- More than one kind of appointment

---

## Open items for the owner

1. Review the assumptions at the top of `brainstorm.md` — especially A1–A4 and A7.
2. Read the advisor's first review (summarised in the setup hand-over message).
