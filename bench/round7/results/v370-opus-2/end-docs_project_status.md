# Project Status

<!-- Current state only: milestones, what's done, what's next.
     Completed phases get ONE summary line — full detail lives in docs/changelog.md. -->

**Last Updated:** 2026-12-20 — project set up from the owner's written brief; plan tightened after the first advisor review; nothing built yet
**Project Start:** 2026-12-20

Each story is one outcome that can be built and proven in one sitting. **Tier** says how careful the build must be (see `AGENTS.md` → *Classify every change*).

---

## Current Phase

### MVP — Book a chair (IN PROGRESS)
**Status:** Setup done; building not started. The smallest version the barber and the regulars can really live with.

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase. -->

| # | Story | Tier | Status |
|---|---|---|---|
| M1 | **Skeleton and free-slot logic** — app runs locally; opening hours, shop phone number and timezone in `settings.js`; `slots.js` works out free slots (past, closed, blocked and taken times excluded); first tests; `npm test` recorded as the proof command; CI runs it on every push | load-bearing (manifests, CI) | Not started |
| M2 | **See free slots** — booking page lists the next 14 days' free times by day, phone-first, friendly empty and error states | routine | Not started |
| M3 | **Book a slot** — bookings table (first migration); name + phone form; confirmation showing the time and the shop's number to call or text; double-booking refused by the database with a friendly message; validation messages; at most 2 future bookings per phone number (A4) | load-bearing (schema, personal data) | Not started |
| M4 | **Barber signs in** — one password (hashed secret), signed session cookie, sign out; repeated wrong passwords slowed down; `/owner` shows nothing without it | load-bearing (sign-in, session) | Not started |
| M5 | **The barber's list** — today first, then the next 14 days, in time order, tap-to-call phone numbers | load-bearing (personal data behind sign-in) | Not started |
| M6 | **Cancel a slot** — any upcoming booking; "Are you sure?"; booking marked cancelled, slot free again; then "Let [name] know" with Text and Call buttons that open the barber's own phone | load-bearing (changes data) | Not started |
| M7 | **Close a day or block hours** — the barber marks a day off, a holiday or a lunch hour; those times stop being offered; existing bookings inside them are listed so the barber can let those customers know | load-bearing (schema) | Not started |
| M8 | **Add to my calendar** — the confirmation offers a calendar file to download (free, shares nothing) | routine | Not started |
| M9 | **Wording and phone pass** — all copy read through in the friendly tone, checked on a small phone screen | routine | Not started |
| M10 | **Put it online** — run `/go-live`; free Cloudflare account in the owner's name; secrets set; free-plan limits and built-in database restore re-checked; shop timezone and phone set; a plain "After launch: who does what" note (changing hours, changing the password, getting bookings back) | irreversible (owner approves) | Not started |

---

## Next — v1.0: Ready for every regular

| # | Story | Tier |
|---|---|---|
| V1 | Short privacy note on the booking page (A14) | routine |
| V2 | Old bookings' names and phones wiped after 90 days — owner's yes first (A14) | irreversible |
| V3 | Barber can download all bookings as a simple file (a backup they can open in a spreadsheet) | load-bearing |

## Later — v2.0+: Nice to have

- Customer can cancel their own booking from a private link
- Reminders the day before (SMS costs money — ask first)
- Different service lengths (e.g. haircut + beard)
- Remember a returning customer's name and number on their phone
