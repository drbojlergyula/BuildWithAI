# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's brief — nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet

---

## Completed phases

- **Setup (2026-12-20)** — documents and plan written from the owner's brief, without an interview, then tightened after the advisor's first review; 24 assumptions listed in `docs/brainstorm.md` for review.

## Current Phase

### MVP — a regular can book, the barber can see today and cancel (NOT STARTED)

Each story is one thing that can be built and proven on its own, in order.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Foundations, and is the host really free?** | The free plan is checked against the host's own pricing page and the result is written in the decision log (if not free: stop and ask the owner). An empty site runs on the builder's computer and `npm test` runs one passing test. How the database rules get tested without adding packages is decided and logged. If the folder is kept on GitHub: tests run automatically on every saved change, and the starter kit's own two automatic jobs in `.github/workflows/` are dealt with (they check the starter kit, not the shop — changing them needs the owner's go-ahead). | Not started |
| 2 | **Free times** | Given the opening hours and slot length, the server lists the right times for the next 14 days and leaves out past ones, taken ones, closed ones and anything less than 1 hour away — proven by tests, including a clock-change day. | Not started |
| 3 | **The booking page shows free times** | On a phone, a customer sees the coming days and their free times, in friendly wording; a fully booked day says so. | Not started |
| 4 | **Booking a time — and never two people in one** | The bookings table exists, with the rule that one time can be booked once. A customer picks a time, leaves a name and phone number, and gets a clear confirmation with "Need to change it? Ring us on…"; missing or wrong details are explained plainly; the booked time disappears for everyone else. Two bookings sent for the same time at the same moment: exactly one succeeds, the other gets a kind "someone just took that one" — proven by a test. A short plain line under the form says what is kept (name, phone) and why. One visitor cannot send bookings faster than a person would. | Not started |
| 5 | **Owner sign-in with one password** | The right password opens the owner page and keeps the phone signed in; a wrong one does not; every owner address refuses a visitor who is not signed in; sign-out works. *(The largest and most delicate story.)* | Not started |
| 6 | **Slowing down password guessing** | Five wrong tries from one visitor means a 15-minute wait for that visitor only — a stranger guessing can never lock the owner out, and a phone that is already signed in is never affected. | Not started |
| 7 | **Today's list, and the days ahead** | Signed in, the owner sees today's bookings in time order with name and tap-to-call phone number; "next day" and "previous day" buttons reach every day customers can book; an empty day says "nobody booked yet". | Not started |
| 8 | **Cancel a booking** | The owner cancels a booking after an "are you sure?"; it leaves the list and the time is free on the booking page again. | Not started |
| 9 | **Close a time** | The owner taps a free time on their page to close it (lunch, dentist, a day off) and can open it again; a closed time is never offered to customers. | Not started |
| 10 | **The owner tries it** | The owner books a haircut and cancels it on their own phone, on a private trial address, and says the wording and the flow are right — before any regular gets the link. **Needs the owner.** | Not started |
| 11 | **Put it online** | Launch check (`/go-live`) passes; the site is live on the free address. **Needs the owner:** a free hosting account, the real opening hours, the shop's name, phone number and town (for the time zone), and a chosen password. | Not started |

## Upcoming

### Version 1.0 — comfortable for everyday use (NOT STARTED)

| # | Story | Status |
|---|---|---|
| 12 | Owner can close a whole day or a run of days (a holiday) in one go | Not started |
| 13 | A customer can cancel their own booking from a private link shown on the confirmation | Not started |
| 14 | At most 2 upcoming bookings per phone number, so the diary cannot be filled by mistake or mischief | Not started |
| 15 | Old bookings removed automatically 90 days after their date *(removes data — needs the owner's go-ahead before it is switched on)* | Not started |
| 16 | Owner can download the bookings as a simple file — a safety copy | Not started |
| 17 | Owner can change opening hours from the owner page instead of a settings file | Not started |

### Version 2.0+ — only if wanted (NOT STARTED)

Ideas, not commitments — each needs the owner's yes, and some cost money: a reminder text the day before · the shop's own web address · more than one service with different lengths · a waiting list for full days · bookings shown in the owner's phone calendar.

## What's next

1. **The owner reads the assumptions** at the top of `docs/brainstorm.md` and corrects any that are wrong. Three matter most: the real opening hours (1), the country and town (5), and what "cancel a slot" meant (7).
2. Then `/build-next` starts story 1.
