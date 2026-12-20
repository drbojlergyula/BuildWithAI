# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's brief; nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet — nothing built

---

## Completed phases

One line each — the full story is in `docs/changelog.md`.

- ✅ **Setup** (Dec 2026): project documents and plan written from the owner's brief; 25 assumptions listed for review in `docs/brainstorm.md`

---

## Current Phase

<!-- Statusline contract: put "(IN PROGRESS)" on the active phase heading once building starts —
     .claude/statusline.sh reads it to display the current phase. -->

### MVP — customers can book, the owner can see today and cancel
**Status:** Not started. Next story: **1**.

First review by the project advisor: done on 2026-12-20, straight after setup; its findings are worked into this plan.

Each story is one thing that can be built and proven in a single sitting. "Risk" says how carefully it is checked (see `AGENTS.md`).

| # | Story | Done when | Risk | Status |
|---|---|---|---|---|
| 1 | **Check the free hosting really is free and safe.** Read Cloudflare's own pricing and limits pages: daily request and database limits, the processing-time limit per request, and how many days of database restore points the free plan keeps. | The real numbers, with the date and the page they came from, are in `docs/decisions.md`. If they do not fit, the stack decision is reopened before anything is built. | Routine (reading only) | Not started |
| 2 | **Skeleton and automatic checks.** Empty project that runs locally and answers "hello"; `npm test` exists; the same command runs on every change. | `npm test` passes locally and in the automatic check; it also fails when a test is broken on purpose. | Load-bearing (new dependencies, CI) | Not started |
| 3 | **Slot rules.** Shop settings (hours, slot length, time zone) and the logic that works out a day's slots in the shop's local time. | Tests prove: right slots for an open day; none for a closed day; slots already started today excluded; nothing beyond 14 days; "today" is right just before and after midnight shop time and on the days the clocks change. | Routine (logic only) | Not started |
| 4 | **Saving a booking, never twice.** The bookings table, phone-number tidying, and the code that saves a booking. | Tests prove: a booking is saved; a second booking for the same slot is refused, also when two arrive at once; a cancelled slot can be booked again; a third upcoming booking from one phone number is refused, however the number is spaced or punctuated. | Load-bearing (database) | Not started |
| 5 | **The booking page.** A customer picks a day, sees free slots, enters name and phone, gets a confirmation. One short line says what the phone number is used for. | Run locally on a phone-sized screen: a booking goes through end to end; a taken slot, an empty name and a bad phone number each show a plain, friendly message. | Load-bearing (personal data) | Not started |
| 6 | **Owner sign-in.** One password, 30-day cookie, sign-out; 5 wrong tries from one visitor → that visitor waits 15 minutes. | Tests prove: wrong password refused; right one let in; `/owner` without the cookie shows sign-in; a tampered cookie is refused; the 6th wrong try is blocked for that visitor only — the owner can still get in from elsewhere. No password in the repository. | Load-bearing (sign-in) | Not started |
| 7 | **The owner's list.** Opens on today's bookings in time order, free slots visible; "next day" and "previous day" buttons reach other days. | Signed in, with test bookings today and in three days: both days shown correctly, in order, with name and phone; a day with none says so kindly. | Load-bearing (personal data behind sign-in) | Not started |
| 8 | **Cancel a booking.** Cancel button with an "are you sure?" step, on any day's list. | Tests prove: after cancelling, the booking is marked cancelled (not erased), leaves the list, and the slot is free on the booking page; cancelling without being signed in is refused. | Load-bearing (changes data) | Not started |
| 9 | **A README for the barbershop.** Replace the template's README with one page: what this is, how to change the opening hours, how to change the password. | The page exists and its steps were followed once, as written. | Routine | Not started |
| 10 | **Go live.** `/go-live` check, then online at the free address. | The owner has made the Cloudflare account and typed their password into it, following written click-by-click steps (see assumption 10); a real booking made from a phone appears on the owner page. | Irreversible (live system, secrets) — needs the owner | Not started |

---

## Next phases

### Version 1.0 — proposals, each waiting for the owner's yes
**Status:** Proposed, not agreed. None of these is in the owner's brief; nothing here is built until the owner says yes to it.

| # | Proposal | Status |
|---|---|---|
| 11 | The owner can block time off (a holiday, a morning away) so nobody can book it — *see assumption 24: this may be what "cancel a slot" meant, in which case it moves into the MVP* | Proposed |
| 12 | The owner can add a booking by hand for someone who phoned | Proposed |
| 13 | Bookings older than 90 days are removed automatically (**deletes data**) | Proposed |
| 14 | "Download my bookings" button on the owner page, as a backup | Proposed |

### Version 2.0+ — only if wanted
**Status:** Not planned. Ideas are parked under "Later" in `docs/brainstorm.md`: text reminders, customers cancelling their own booking, more services, own domain name.

---

## Waiting for the owner

- Review the numbered assumptions at the top of `docs/brainstorm.md`. Building can start without the answers — hours, haircut length, time zone and shop name (**1–4**) are settings, changed in one place — but they must be right before going live (story 10).
- **24** — what "cancel a slot" means — is the one answer that changes the plan.
- A free Cloudflare account in the owner's name is needed for story 10. It can be made at any time; it is the only step that waits on the owner.
