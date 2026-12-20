# Project Status

<!-- Update after major milestones. Completed phases get ONE summary line — detail lives in docs/changelog.md.
     Statusline contract: keep "(IN PROGRESS)" on the active phase heading. -->

**Last Updated:** 2026-12-20 — project set up from the owner's brief; nothing built yet
**Project Start:** 2026-12-20
**Last independent check:** none yet

---

## Completed phases

- ✅ **Setup** (2026-12-20): spec, architecture, house rules and plan written from the owner's brief; 16 assumptions waiting for the owner's review in `docs/brainstorm.md`

---

## Current Phase

### ✂️ MVP — book a haircut, see today's list (IN PROGRESS)
**Status:** Not Started — next step: owner skims the assumptions, then `/build-next` builds S1. Settings guesses (A1–A3, A10) only need confirming before S11 — they live in one file.

Each story is one outcome that can be built and proven in one sitting. Tier = how much checking it needs (see `.claude/rules/engineering.md`).

| # | Story | Done when | Tier | Status |
|---|---|---|---|---|
| S1 | Empty app runs locally, with a test command | `npx wrangler dev` shows a "Coming soon" page; `npm test` runs one passing test | Load-bearing (new dependencies) | Not Started |
| S2 | Bookings table | Migration creates the table; the database refuses a second active booking for the same date and time (test) | Load-bearing (schema) | Not Started |
| S3 | Free-slot calculation | From settings + bookings + "now": correct free slots; no past times, nothing outside hours, cancelled bookings free their slot (tests) | Routine | Not Started |
| S4 | Booking page shows free slots | On a phone-sized screen a customer sees the next days and their free times | Routine | Not Started |
| S5 | Customer books a slot | Name + phone saved; friendly confirmation with an "Add to my calendar" button (free calendar file); one-sentence privacy note on the form; taken slot → kind message and fresh list; bad input → friendly message; spam guards from A14 (at most 2 upcoming bookings per phone, hidden spam-trap field, name/phone checks) (tests + run in browser) | Load-bearing (personal data) | Not Started |
| S6 | Owner password page | Right password → owner page; wrong → friendly message; owner endpoints refuse anyone not signed in; repeated wrong tries slowed (tests) | Load-bearing (sign-in) | Not Started |
| S7 | Owner sees today's list | Today's bookings in time order with name and a tap-to-call phone number; empty day says so kindly | Load-bearing (personal data) | Not Started |
| S8 | Owner cancels a slot | "Are you sure?" → booking marked cancelled, still shown as cancelled; slot free again on the booking page (tests) | Load-bearing (changes data) | Not Started |
| S9 | Owner blocks off time | Owner can close a whole day or a stretch of hours (day off, holiday, lunch); those times disappear from the booking page; existing bookings in that time are shown so the owner can phone them (tests) | Load-bearing (changes data) | Not Started |
| S10 | Owner sees other days | Arrows on the owner page for the previous / next day, so tomorrow's customers can be phoned ahead | Load-bearing (personal data) | Not Started |
| S11 | Put it online for free | `/go-live` passes; owner has confirmed A1–A3 and A10 (hours, slot length, booking window, time zone); app runs on a free `workers.dev` address with the real password set as a secret; the database's built-in restore has been tried once and the steps written down; owner has the two links | Irreversible-adjacent (infrastructure, secrets) — owner's click | Not Started |
---

## Version 1.0 — comfortable for everyday use (Not Started)

| # | Story |
|---|---|
| V3 | Owner can add a booking themselves, for a customer who phoned or walked in |
| V4 | Owner can change opening hours from their page instead of a settings file |
| V5 | A fuller privacy page: what is kept, why, for how long (the one-line note ships in S5) |
| V6 | Old bookings are cleaned up automatically after a set time (A12) — deletes data, needs the owner's approval when built |
| V7 | Owner can download all bookings as a simple file (a backup they can keep) |
| V8 | Customer gets a personal link to cancel their own booking (A4) |

## Version 2.0+ — later ideas (Not Started)

- Reminder text messages or e-mails the day before — **costs money, ask first**
- Own web address, e.g. a `.com` — **costs money, ask first**
- More than one service (e.g. beard trim) with different lengths
- A second chair / a second barber
- The booking page in a second language
