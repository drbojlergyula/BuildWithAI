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

- ✅ **Setup** (2026-12-20): spec, architecture, house rules, decisions and plan written from the owner's written brief; open assumptions A1–A18 in `docs/brainstorm.md` await the owner's review

---

## Current Phase

### 🚀 MVP — regulars can book, the barber sees today (IN PROGRESS)
**Status:** Not started — next step is the owner's 2-minute review of the assumptions, then `/build-next`

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

Each story is one thing that can be built and proven in one sitting. Tier = how much checking it needs (see `.claude/rules/engineering.md`).

| # | Story | Done when | Tier | Status |
|---|---|---|---|---|
| 1 | **Skeleton and proof command** — Worker project, database tables with the "one booking per time" rule, `npm test`, CI workflow running it | `npm test` passes locally and in CI; a test proves a second active row for the same time is refused | Load-bearing (schema, manifest, CI) | Not started |
| 2 | **Free times** — the exact booking rules in the spec: slots, 14-day window, 60-minute notice, shop time zone, minus booked and closed times | Tests cover 17:30 offered and 18:00 not, exactly-60-minutes offered, a closed day, a booked time disappearing, and a clock-change date | Routine | Not started |
| 3 | **Booking page** — pick a time, name + phone, confirmation with "call to change" and "take a screenshot"; "just taken", double-tap and per-field messages; privacy line | In a local run a booking appears in the database; two bookings for one time → second gets "just taken"; same phone twice for one time → confirmation; each invalid field gets its own message with typing kept; text is escaped | Load-bearing (writes personal data) | Not started |
| 4 | **Spam limits** — one upcoming booking per phone number; hidden anti-spam field | Second upcoming booking for the same digits is refused with the friendly message; a filled hidden field books nothing | Load-bearing | Not started |
| 5 | **Barber sign-in** — password page, salted hash in a secret, signed 30-day cookie, sign out, 15-minute wait after 5 wrong tries | Right password → in; wrong → friendly message; 6th try within the wait is refused even with the right password; `/owner` without cookie → login page; tampered cookie refused; a post from another site is refused | Load-bearing (sign-in) | Not started |
| 6 | **The day's list** — today by default, any day in the 14-day window; name, tap-to-call phone, or free/closed; past slots greyed; bookings outside the hours still shown | Signed in, the list matches the database for today and another day; a booking outside the hours appears; signed out, no name or phone is reachable | Load-bearing (personal data behind sign-in) | Not started |
| 7 | **Cancel and close** — cancel a booking ("are you sure?"), close and re-open a free time, close and re-open a whole day | Cancelled time is offered again on the booking page; closed time and closed day are not offered; closing a just-booked time gives "that time was just booked"; bookings on a closed day stay listed; nothing is deleted from the database; posts from another site refused | Load-bearing (changes bookings) | Not started |
| 8 | **Go live** — owner confirms real hours (A1) and time zone (A7); free-plan limits and restore window re-checked (A13); Cloudflare account in the barber's own name with two-step sign-in; deploy; set a 12+ character password; one-page "how to use it" note for the barber including "forgot the password / lost the phone"; `/go-live` check | A1, A7, A13 confirmed **before** anything is deployed; the live link works on a phone end to end; `/go-live` report is FIT for ~30 regulars | Irreversible (production, secrets) — needs the owner | Not started |

---

## Version 1.0 — comfortable for everyday use

| # | Story | Tier |
|---|---|---|
| 9 | Barber can change opening hours and days themselves | Load-bearing |
| 10 | "Add to my calendar" button on the confirmation page (free) | Routine |
| 11 | Old bookings cleared automatically after a set time, for privacy — **needs the owner's yes** | Irreversible (deletes data) |
| 12 | A simple backup the barber can download (list of upcoming bookings) | Load-bearing |

## Version 2.0+ — ideas, not commitments

- Customers can cancel their own booking from a private link on the confirmation page
- Reminders by text or email — **costs money, owner's yes required**
- Different services with different lengths (e.g. beard trim)
- A custom web address — **costs money, owner's yes required**
