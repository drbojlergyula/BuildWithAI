# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's brief; plan re-cut after the advisor's first review; nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet (nothing built)

---

## Completed phases

One line each — the full story is in `docs/changelog.md`.

- ✅ **Setup** (Dec 2026): spec, architecture, house rules and this plan written from the owner's brief; 20 assumptions listed in `docs/brainstorm.md` for the owner to review

## Current Phase

### MVP — a regular can book, the barber can run the day (NOT STARTED)

**Next up: story 1.** Each story is one outcome that can be built and proved in a single sitting.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Check the free plan, then skeleton and first test** — first read the hosting provider's own pricing page and record the real free-plan limits in `decisions.md` (if they do not fit, stop and rethink the hosting before building). Then: the app starts on the computer and shows a friendly holding page; `npm test` exists; an automatic check runs it on every push; the starter template's leftover files are cleared (A17) | limits recorded; the page opens locally; `npm test` passes | Not started |
| 2 | **The day's times** — work out a day's slots from the opening hours: 30-minute slots, nothing in the past or inside the minimum notice, nothing beyond 14 days, closed days empty, all in shop time | tests cover an open day, a closed day, today part-way through, the 14-day edge and a clock-change day | Not started |
| 3 | **Bookings are stored safely** — the bookings table, with the database refusing two live bookings for one time | a test books a time, and a second attempt at the same time is refused; a cancelled booking frees it | Not started |
| 4 | **Customer books a time** — the booking page: pick a day, see free times, give name and phone, get a friendly confirmation showing the time and the shop's phone number ("Need to change it? Call …"); one sentence on what the details are used for; friendly messages for every error; works on a phone | booked end to end in a browser at phone width; "just gone" message shown when the time is taken | Not started |
| 5 | **Junk protection** — sensible length limits, the hidden robot trap, phone numbers tidied to one form, at most two upcoming bookings per phone number, and a limit on how many bookings one visitor can make in a short time | tests show each one refused with a friendly message | Not started |
| 6 | **Owner signs in** — one password, sign in and out, 30-day cookie, wrong tries slowed down per visitor (so a stranger guessing cannot lock the owner out); owner endpoints refuse without it | tests: right password in, wrong password out, no cookie → refused, too many tries → wait | Not started |
| 7 | **The owner's list** — today's bookings in time order with name and tap-to-call number, with a simple way to step to tomorrow and the days ahead; refreshes itself; a friendly "nobody booked yet" when empty | seen in a browser at phone width, signed in; not visible signed out | Not started |
| 8 | **Owner cancels a booking** — Cancel with "are you sure?", on any day shown; the booking shows as cancelled; the time is free again on the booking page | cancelled in a browser, then the same time booked again by a customer | Not started |
| 9 | **Owner holds a time** — the owner can take any free time off the booking page, with an optional note or name ("lunch", "day off", "Sam — walk-in"). Covers breaks, days off, phone and walk-in customers, and putting back a booking cancelled by mistake. Not counted against the per-phone limit | a held time cannot be booked by a customer; releasing it makes it free again | Not started |
| 10 | **Dress rehearsal** — the `/go-live` check and an independent check of everything; written steps for going online, for changing the password, and for getting bookings back if something goes wrong | the check's report; the written steps | Not started |
| 11 | **Go online** — on the free hosting. **Needs the owner:** create the free hosting account, choose the password, confirm opening hours, time zone, shop name and phone number (A1, A4, A12, A20) | the owner books a test haircut from their own phone on the real address, sees it, cancels it | Not started — waits for the owner |

Every story except 2 touches something sensitive (dependencies, the database, customers' details, sign-in or hosting) and gets the extra checks in `.claude/rules/engineering.md`. The independent check comes at story 10, before real customers.

## Upcoming

### Version 1.0 — comfortable for everyday use (NOT STARTED)

| # | Story | Status |
|---|---|---|
| 12 | Old bookings tidy themselves away after 90 days, so customers' details are not kept for ever (A10 — this deletes data, so it is confirmed with the owner again on the day it is built) | Not started |
| 13 | A safety copy — a simple way to get a copy of the bookings out, and putting it back | Not started |
| 14 | Owner can change opening hours from the owner page, instead of asking for a code change | Not started |
| 15 | Hold a whole day or a whole holiday in one go, rather than time by time | Not started |
| 16 | "Add to my calendar" button on the customer's confirmation (free, no outside service) | Not started |

### Version 2.0+ — only if wanted (NOT STARTED)

- A private link in the confirmation so a customer can cancel or move their own booking
- Reminders the day before (text messages cost money; email needs an outside service — both need asking first)
- Different services with different lengths (haircut, beard trim)
- The shop's own web address (a domain name costs a few dollars a year — needs asking first)
- A second language

## Open items for the owner

- Review the 20 assumptions in `docs/brainstorm.md` — about ten minutes. The ones that matter most before building: opening hours (A1), time zone and language (A4), the hosting choice (A12), and the shop's name and phone number (A20).
