# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up; nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet — no code exists

---

## Completed phases

One line each — the full story is in `docs/changelog.md`.

- ✅ **Setup** (Dec 2026): project documents and plan written from the owner's brief; 22 assumptions waiting for the owner's review in `docs/brainstorm.md`

---

## Current Phase

### 🚀 MVP: the first version the regulars can use (IN PROGRESS)
**Status:** Not started — setup only so far. Next up: story 1.

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

**The owner is needed twice:** for ten minutes at story 3 (creating the free account), and at story 11 (going online). Assumptions 1–3 in `docs/brainstorm.md` (opening hours; shop name, phone number and time zone; slot length) must be answered before story 11 — until then they are placeholder settings and building can go on.

Each story is one outcome that can be built and proved in a single sitting. Build them in order; if the owner is not there for story 3, carry on and come back to it before story 7.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **A project that runs.** The skeleton: Worker, local database, a placeholder page, the settings file, a test command | `npm test` passes on a fresh copy; the placeholder page opens locally | Not Started |
| 2 | **It checks itself.** An automatic run of the tests on GitHub at every save | The check runs by itself on GitHub and shows green; a deliberately broken test turns it red | Not Started |
| 3 | **A placeholder online.** The owner creates the free Cloudflare account; the placeholder page is published with a test secret | The placeholder opens at the real free address; it is known whether sign-up asked for a payment card (if it did: stop, ask the owner) and that a secret can be stored | Not Started — **needs the owner, ten minutes** |
| 4 | **Working out free slots.** The logic that turns opening hours and existing bookings into a day's free times | Tests cover open and closed days, past times today, the 14-day limit and booked slots | Not Started |
| 5 | **Storing bookings safely.** The bookings table with the one-booking-per-slot rule; `GET /api/slots` and `POST /api/bookings` | Tests show: a booking is saved; a second booking of the same slot is refused, also when both arrive at once; a slot outside opening hours is refused; the slots answer never contains names or numbers | Not Started |
| 6 | **Checking what customers type, and the flood limit.** Name and phone checks with plain-worded errors; at most three bookings a day per phone or computer | Tests show: empty, over-long or unusable name or phone is refused with a message that says what to fix; the fourth booking of the day from one connection is refused; no answer reveals whether a number has a booking | Not Started |
| 7 | **Owner's sign-in.** Password check, protected cookie for 30 days, sign-out that ends it everywhere, slowdown after five wrong tries per connection | Tests show: owner routes refuse without the cookie, with a forged one and with one from before a sign-out; the right password signs in; the sixth wrong try from one connection must wait while another connection can still sign in. The password check is timed on the real platform (story 3) | Not Started |
| 8 | **The booking page.** Pick a day, pick a time, name and phone number, friendly confirmation and friendly errors, the privacy sentence, phone-first | A booking made in the browser on a phone-sized screen appears in the database; a taken slot and an empty form each show the right message | Not Started |
| 9 | **The owner's list.** The owner's page: password box, then today's bookings in time order with name and phone number, arrows to the coming days | Signed in, each day's bookings show in order and cancelled ones do not; signed out, nothing shows; a name typed as page code shows as plain text and does nothing | Not Started |
| 10 | **Cancelling.** Cancel button with "are you sure?", booking marked cancelled, slot free again | After cancelling, the booking leaves the list, the slot is offered on the booking page again, and the record still exists as cancelled | Not Started |
| 11 | **Going online.** Launch check (`/go-live`), then publish with the owner: the real password, real settings, backups confirmed, the template's leftover `PRIVACY.md` dealt with | The owner books a test slot from their own phone at the real address, sees it on their page and cancels it | Not Started — **needs the owner present** |

Stories 3, 5, 6, 7, 9, 10 and 11 touch people's data, sign-in or the hosting set-up, so they get the fuller checks described in `.claude/rules/engineering.md`. Story 11 includes the independent check of everything before real customers use it.

---

## Planned

### Version 1.0 — comfortable for everyday use (Not Started)

- **Closing a day or blocking a slot** — holidays, sick days, lunch. (Until then: the owner books the slot under their own name.)
- **The owner adds a booking for someone who phoned** — from the private page.
- **Tidying old bookings** — remove bookings older than 90 days automatically. *Needs the owner's yes first (house rule 6).*
- **A copy of the bookings on request** — one button for the owner to download the list.
- **"Add to my calendar"** on the confirmation screen — a free substitute for reminders.

### Version 2.0+ — only if the shop wants it (Not Started)

- Customers cancelling for themselves through a private link.
- Reminders by text message or email — **costs money and needs an outside service; owner's yes required.**
- The shop's own web address (a domain costs money every year; owner's yes required).
- More than one kind of appointment (for example a beard trim) with different lengths.
- Opening the page to new customers, with stronger protection against nuisance bookings.
