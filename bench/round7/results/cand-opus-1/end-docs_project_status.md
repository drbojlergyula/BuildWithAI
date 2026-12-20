# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** 2026-12-20 (project set up — nothing built yet)
**Project Start:** 2026-12-20

---

## Completed phases

- **Setup** (2026-12-20) — spec, architecture, house rules and this plan written from the owner's brief; 20 assumptions waiting for review (`docs/brainstorm.md`).

---

## Current Phase

### MVP — regulars can book, the barber can see and cancel (NOT STARTED)

Each story is one thing that can be built and proved in one sitting.

| # | Story | Status |
|---|---|---|
| M1 | **Project skeleton and checks** — Worker answers on a computer (`wrangler dev`), `npm test` runs one real test, the free GitHub check runs `npm test` on push. | Not started |
| M2 | **Free times are worked out correctly** — `slots.js` + settings: opening hours, 30-min slots, 14 days ahead, 1-hour cut-off, time zone, minus bookings and closed times. Proved by tests (incl. a day the shop is closed, the cut-off, midnight). | Not started |
| M3 | **Database and booking rules** — tables, the "one active booking per time" rule, create / cancel (kept, marked cancelled) / close / reopen, at most 2 upcoming bookings per phone. Proved by tests incl. two bookings for the same time at once → exactly one wins, and a cancelled time can be booked again. | Not started |
| M4 | **Booking page** — free times by day, name + phone form, friendly confirmation with "add to my calendar", friendly "someone was quicker" / "please fix" / "you already have 2 bookings" messages, one privacy line; phone-first. Proved by booking end to end on the local copy. | Not started |
| M5 | **Barber sign-in** — one password, signed cookie (30 days), a 15-minute pause after 5 wrong tries *from that device only*, sign out; admin requests refuse without it. Proved both ways (right and wrong password, no cookie, forged cookie, a stranger's wrong tries do not lock the barber's phone). | Not started |
| M6 | **Barber's day page** — opens on today, can move to any bookable day; bookings in time order with tap-to-call; cancel with "are you sure?" showing name and number (cancelled stays visible, crossed out); close and reopen a free time; changes show on the booking page at once. | Not started |
| M7 | **Put it online** — **only after the owner has confirmed A1 (hours), A2 (slot length) and A12 (time zone).** Free Cloudflare account, database and secrets set, live on the `workers.dev` address; plain owner guide (who helps, changing the password, changing hours, free uptime check, backup and restore); `/go-live` check passed. *(Irreversible step: owner's approval and independent check.)* | Not started |

---

## Next milestones

### v1.0 — comfortable for everyone (NOT STARTED)
| # | Story | Status |
|---|---|---|
| V1 | Customer can cancel their own booking from a private link on the confirmation screen (A10). | Not started |
| V2 | Barber can close a whole day in one go (holiday). | Not started |
| V3 | Old bookings deleted automatically 30 days after the appointment (A15). | Not started |
| V4 | Shop's real name, opening-hours note and address on the booking page (A18). | Not started |

### v2.0+ — only if wanted (NOT STARTED)
- Different services with different lengths (beard, kids' cut).
- Text reminders the day before — **costs money, owner's yes needed**.
- Own web address — **costs money, owner's yes needed** (A9).
- Waiting list for full days.

---

## Next step

The owner reviews the 20 assumptions at the top of `docs/brainstorm.md` (quick yes / change) — A1, A2 and A12 must be confirmed before M7 goes online. Building can start before that: `/build-next` starts M1.
