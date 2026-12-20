# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's brief; nothing built yet)
**Project Start:** December 2026

**Last independent check:** none yet — nothing has been built

---

## Completed phases

- ✅ **Setup** (2026-12-20) — spec, architecture, house rules and this plan written from the owner's brief; 21 assumptions listed in `docs/brainstorm.md` for review.

---

## Current Phase

### MVP — regulars can book, the owner runs the diary (IN PROGRESS)
**Status:** Not started — planned, waiting for the first `/build-next`

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

Each story is one thing that can be built and proven in a single sitting. Built in this order.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Check the hosting is really free** — look up the current free allowances and restore points of the chosen host, before anything is built on it | the numbers are written in `decisions.md`; if it is not free or not safe, the stack is changed now, on paper | Not started |
| 2 | **A running skeleton** — an empty friendly page served on the developer machine, with a test command | the page opens locally and `npm test` passes | Not started |
| 3 | **Free slots** — shop settings (hours, 30-minute slots, 14 days ahead) and the bookings table; the server can list a day's free slots | tests show the right slots for an open day, a closed day, a day with bookings, and no slots in the past | Not started |
| 4 | **Saving a booking, with its rules** — the server accepts a booking | tests show: a booking is saved; the same slot cannot be booked twice, even at the same instant; missing details are refused with a plain message; one upcoming booking per phone number (digits compared, A20) | Not started |
| 5 | **The booking page** — pick a day and a slot, leave name and phone, see a confirmation; a one-line privacy note | a booking made on the page appears in the database; every refusal shows a kind message; comfortable at phone width | Not started |
| 6 | **Owner sign-in** — one password, sign out, slow-down on wrong tries | the owner page and its data cannot be reached without the password; a wrong password gets a kind message; many wrong tries are slowed down | Not started |
| 7 | **The owner's list** — opens on today's bookings in time order with name and phone; the owner can step to other days | the list matches the bookings made; an empty day says so nicely; a booking next week can be found; comfortable at phone width | Not started |
| 8 | **Cancel a slot** — the owner cancels any upcoming booking (with an "are you sure?") | the booking leaves the list, is kept as cancelled, and the slot shows as free again on the booking page | Not started |
| 9 | **Time off** — the owner can close a slot or a whole day (lunch, a day off, a holiday) and open it again | closed times are not offered on the booking page; the per-phone limit does not get in the owner's way | Not started |
| 10 | **Plain-spoken read-through** — every message on both pages read for plain, friendly wording | no technical words anywhere a person looks | Not started |
| 11 | **Go online** — put it on the free web address | regulars can book at a real address; cost is $0. *Needs the owner: create the free hosting account, choose the password, confirm hours, shop name and time zone (A1, A4, A8, A9).* | Not started |

---

## Planned

### Version 1.0 — comfortable for everyday use (NOT STARTED)

| # | Story | Status |
|---|---|---|
| 12 | Owner can download the bookings as a file, as a safety copy | Not started |
| 13 | Bookings older than 90 days are removed automatically — **needs the owner's yes first** (house rule: no erasing in bulk without asking) | Not started |
| 14 | Tests run automatically on every change (free) | Not started |
| 15 | Protection against nuisance bookings on the public page, if it turns out to be needed | Not started |

### Version 2.0+ — only if wanted (NOT STARTED)

- "Add to my calendar" on the confirmation; reminders the day before (costs money — ask first)
- Customers cancel or move their own booking through a private link
- A choice of services with different lengths (cut, beard, both)
- A custom web address (about $10 a year — ask first)
- A second chair or a second barber

---

## What's next

1. The owner reads the ★ assumptions in `docs/brainstorm.md` (opening hours, slot length, shop name, time zone) and corrects any that are wrong.
2. `/build-next` starts with story 1 — the hosting check.
