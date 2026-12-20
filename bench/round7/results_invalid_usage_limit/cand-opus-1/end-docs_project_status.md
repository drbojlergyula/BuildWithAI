# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** 2026-12-13 (project set up from the owner's written brief; nothing built yet)
**Project Start:** 2026-12-13

---

## Completed phases

*(none yet)*

## Current Phase

### MVP: book a haircut, see today's list (NOT STARTED)

The smallest version the regulars can actually use. Each story is one thing that can be built and proven in one sitting.

| # | Story | Done when | Tier | Status |
|---|---|---|---|---|
| 1 | **Skeleton and proof command** | Worker runs locally with Wrangler; `npm test` runs and passes; settings and wording files exist; bookings table migration applies to a local database | Load-bearing (manifest, schema) | Not Started |
| 2 | **Customer sees free times** | Booking page lists free 30-minute times for the next 14 days from the settings; past, closed and booked times are hidden; looks right on a phone. Tests cover the free-times logic | Routine | Not Started |
| 3 | **Customer books a time** | Name + phone + chosen time saves a booking and shows a confirmation with day and time; missing or bad input shows a friendly message; a second booking for the same time is refused with a friendly message (tested) | Load-bearing (personal data) | Not Started |
| 4 | **Barber's password and today's list** | `/barber` asks for the password; wrong password refused; right password shows today's bookings in time order with tap-to-call numbers; logging out works; without the cookie no name or number is reachable (tested) | Load-bearing (sign-in, session) | Not Started |
| 5 | **Barber cancels a booking** | Cancel asks "are you sure?", marks the booking cancelled, and the time shows as free again on the customer page (tested) | Load-bearing (changes data) | Not Started |
| 6 | **Put it online for free** | Step-by-step guide for the barber's own Cloudflare account; the page works at its `workers.dev` address on a real phone; password set as a secret. Runs through `/go-live` first | Irreversible-adjacent (infrastructure, secrets): owner's click | Not Started |

## Next phases

### Version 1.0: comfortable for daily use (NOT STARTED)
- Barber closes a whole day (holiday, sick day), and existing bookings that day are listed for him to call.
- Barber looks at other days, not just today.
- Barber adds a booking himself for someone who phoned or walked in.
- Wrong-password slowdown on the barber's login.
- Hidden spam trap and at most 2 upcoming bookings per phone number.
- Short privacy note on the booking page.
- Old bookings removed automatically after 60 days (irreversible: owner approval, gates and challenge round).
- Barber can download his bookings as a simple spreadsheet file (a backup).

### Version 2.0+: nice to have (NOT STARTED)
- Reminders by text or email (paid; owner's yes first).
- Customer cancels their own booking from a private link.
- Different services and lengths.
- Weekly view; "add to calendar" on the confirmation.
- Own domain name (about $10 a year; owner's yes first).

## Waiting on the owner
- Real opening hours (A4) and time zone (A9) before go-live.
- A quick look at the assumptions at the top of `docs/brainstorm.md`.
