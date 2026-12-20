# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Completed phases get ONE summary line — full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's written brief; nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet (nothing built)

---

## Completed phases

- ✅ **Setup** (Dec 2026): spec, architecture, house rules, plan and decisions written from the owner's brief; 22 assumptions listed for review in `docs/brainstorm.md`

---

## Current Phase

### 🚀 MVP — customers can book, the owner sees today and can cancel (IN PROGRESS)
**Status:** Not started — planned, waiting for the first `/build-next`

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

Each story is one outcome that can be built and proven in one sitting. Build in this order.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Skeleton that runs** — project files, the test command, and a re-check of the host's current free limits | `npm test` passes one real test; the empty site opens on the developer's machine; free limits confirmed and noted in decisions | Not started |
| 2 | **Tests run automatically on GitHub** | a push runs `npm test` and shows pass or fail | Not started |
| 3 | **Database with the no-double-booking rule** | tests prove a second booking of the same slot is refused, and a cancelled-and-freed slot can be booked again | Not started |
| 4 | **Free slots for a day** — worked out from the shop settings | tests with a fixed clock prove: closed days give none; past, taken and too-far-ahead slots are left out; clock-change days are right | Not started |
| 5 | **Booking page shows free slots** | on a phone-sized screen a customer can pick a day and see its free times | Not started |
| 6 | **Customer books a slot** — name, phone, confirmation, the short privacy line | a booking made on the page is in the database and the customer sees the day and time | Not started |
| 7 | **Friendly refusals** — empty or bad input, a just-taken slot | each case shows a plain message and, for a taken slot, the remaining free times | Not started |
| 8 | **Booking limits** — 2 upcoming per phone number, spam trap | tests prove a third booking is refused politely and the trap blocks a robot-style request | Not started |
| 9 | **Owner sign-in and sign-out** — one password, stays signed in | tests prove: wrong password refused, right one accepted, owner endpoints refuse strangers, sign-out ends it | Not started |
| 10 | **Wrong-password slow-down** — counted per visitor, so a stranger cannot lock the owner out | tests prove the pause starts after 5 wrong tries, ends after 15 minutes, and does not affect a different visitor | Not started |
| 11 | **Owner sees today's list** | after sign-in the owner page lists today's bookings in time order with tap-to-call numbers; an empty day says so kindly | Not started |
| 12 | **Owner cancels a slot** — choosing "free it up" or "keep it closed" | after confirming, the booking leaves the list; the slot is offered again only if the owner chose to free it | Not started |
| 13 | **First visit to the real address** — a hello page on the free hosting, and a measurement that the password check fits inside the free plan's limits | the page opens on the real address from a phone; the measured number is in decisions | Not started — **needs the owner** (free hosting account). Do as early as the owner is available; stories 1–12 do not wait for it |
| 14 | **Go live** — real opening hours, shop name and phone in the settings; password set; restore drill (prove the bookings can be brought back); `/go-live` check with the independent verifier | the owner books a test haircut from their own phone on the real address, sees it, and cancels it | Not started — **needs the owner** |

**Needed from the owner before story 14:** real opening hours, shop name, shop phone number, time zone (assumptions 2 and 3), and a free Cloudflare account (assumption 13).

---

## Next

### Version 1.0 — comfortable for everyday use (NOT STARTED)
- Owner can look at tomorrow and other days, and cancel there *(first in line — until then a future booking can only be cancelled on its own day)*
- Owner can block time off (a holiday, a long lunch) so customers cannot book it
- Owner can add a booking by hand for someone who phoned
- Appointments older than 90 days are removed automatically *(assumption 17 — needs the owner's confirmation; it deletes data)*
- A short README about the shop's booking page replaces the template's *(assumption 22)*

### Version 2.0+ — only if wanted (NOT STARTED)
- Reminder text the day before *(paid — needs the owner's yes)*
- Customers cancel or move their own booking through a private link
- A custom web address *(paid — needs the owner's yes)*
- More than one kind of appointment (beard trim, child's cut)
- "Add to my calendar" button on the confirmation
