# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** 2026-12-20 (project set up from the owner's brief; nothing built yet)
**Project Start:** 2026-12-20

---

## Completed phases

*(none yet)*

---

## Current Phase

### MVP — book a slot, see the list, cancel, block time off (NOT STARTED)

The smallest version the barber can actually run a week on. Widened after the first advisor review (2026-12-20): the barber sees and cancels upcoming days, not only today, and can block time off. Each story is one result that can be built and proven in one sitting. Tier = how much checking it needs (see `.claude/rules/engineering.md`).

| # | Story | Done when | Tier | Status |
|---|---|---|---|---|
| 1 | **Skeleton and first check** — a Worker that serves a placeholder booking page locally; `npm test` runs one passing test; CI runs `npm test` on every push; `.gitignore` covers `.dev.vars`, `node_modules/`, `.wrangler/`; the template's own `validate-template.yml` workflow is removed or switched off so it doesn't fail on this project | `npm run dev` shows the page; `npm test` passes; the CI workflow runs; `git status` after a local run shows no `.dev.vars` | LOAD-BEARING (manifest, lockfile, CI) | Not Started |
| 2 | **Bookings table** — first migration: `bookings` table with the unique rule on (date, time) for active bookings | migration applies on a local copy; a test proves a second active booking of the same slot is refused, and a cancelled one does not block it | LOAD-BEARING (schema) | Not Started |
| 3 | **Working out free slots** — opening hours + bookings + "now" → free slots for the next 14 days; `GET /api/slots` | tests cover: closed days, past slots, minimum notice (1 hour, A3), last slot of the day, booked and blocked slots hidden, cancelled slots shown again, just before/after local midnight, both daylight-saving switch days | ROUTINE | Not Started |
| 4 | **Booking page** — days and free slots, pick one, name + phone, confirm; friendly confirmation and error messages; a short plain privacy note; at most two upcoming bookings per phone number; `POST /api/bookings` | in a browser on phone width: a booking succeeds and the slot disappears; empty/wrong fields show what to fix; a slot taken in between shows the "someone just took that one" message; a third upcoming booking with the same number is refused kindly | LOAD-BEARING (stores personal data) | Not Started |
| 5 | **Owner password** — password page, secret, signed cookie (30 days), sign out, slow-down on wrong tries | tests: owner pages and owner API refuse without the cookie, accept with it; wrong password refused; tampered cookie refused; secret scan of the diff clean | LOAD-BEARING (sign-in) | Not Started |
| 6 | **The barber's list** — owner page shows today's active bookings first, then the coming 14 days grouped by day; time, name, tap-to-call number | signed in, the page shows today then upcoming days in order and no cancelled ones; signed out, it is refused | LOAD-BEARING (personal data behind sign-in) | Not Started |
| 7 | **Cancel a booking** — "Cancel" with "Are you sure?" on any upcoming booking (customers phone to cancel, A7); booking marked cancelled, slot free again | after cancelling, the booking leaves today's list, the slot reappears on the booking page, the row still exists marked cancelled | LOAD-BEARING (changes data) | Not Started |
| 8 | **Block time off** — from the owner page, block one slot or a whole day (holiday, illness, lunch); unblock it again. A block is a row with status `blocked`, so the no-double-booking rule covers it | a blocked slot/day disappears from the booking page and a booking for it is refused; unblocking brings it back; existing bookings on a day being blocked are shown to the barber first, not cancelled silently | LOAD-BEARING (changes data) | Not Started |
| 9 | **Put it online** — deploy to Cloudflare's free plan, set the two secrets, apply the migration, set the shop's time zone; `/go-live` check | blocked until the shop's country and time zone are confirmed (A11, A15); the barber can book a test slot from a phone on the live address and see and cancel it on the owner page; the "if something goes wrong" steps in `docs/architecture.md` are checked once; `/go-live` report is FIT | IRREVERSIBLE (production + secrets: owner's click) | Not Started |

---

## Upcoming

### v1.0 — comfortable for everyday use (NOT STARTED)
- Owner sets opening hours from the owner page (instead of the settings file)
- Owner adds a booking by hand on the owner page (until then: the barber books phone customers through the public page)
- Repeating weekly lunch break as a setting
- "Add to my calendar" button on the customer's confirmation
- Owner-run backup: download all bookings as a file

### v2.0+ — ideas, each needing the owner's yes (NOT STARTED)
- Customer cancels or moves their own booking through a private link
- Text-message reminders the day before (paid service — ask first)
- Custom web address (small yearly cost — ask first)
- Automatic tidy-up of old bookings (deletes data — explicit approval)
- More than one service or slot length; other languages

---

## Next step

Owner reviews the 17 assumptions at the top of `docs/brainstorm.md`, then `/build-next` builds story 1. Before story 1, the `spec-reviewer` checks the spec once.
