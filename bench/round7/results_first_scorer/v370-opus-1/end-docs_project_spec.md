# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Written on 2026-12-20 from the owner's written brief, without an interview. Anything the brief did not say is a numbered assumption in `docs/brainstorm.md` (A1, A2, …) — the owner can overturn any of them in one sentence.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A regular customer opens a link on their phone, picks a free time for a haircut, leaves their name and phone number, and the time is theirs — no account, no payment, no phone call needed. The barber has a private page, behind one password, that shows today's bookings and lets them cancel a booking or close a time so nobody can book it. It replaces taking bookings by phone or message and keeping them in your head or on paper. At first it is only for the shop's regulars — about thirty people.

## Who Is It For?

- **Customers (regulars)** — want to book a haircut in under a minute, from their phone, at any hour, without calling. Not signed in. Not technical.
- **The barber (owner)** — works alone at one chair, wants to glance at today's list between haircuts and cancel or close a time in one tap. Not technical.

## Features & User Stories

### Booking page (public)
- A customer can see the free haircut times for the next 14 days (A2), grouped by day, so they can choose one that suits them.
- A customer can pick a free time, type their name and phone number, and confirm, so the time is held for them.
- A customer sees a clear confirmation — day, time, "see you then", "to change or cancel, call or message the shop" (A12) and "take a screenshot so you don't forget" — so they know it worked. (A10)
- If someone else took that time a moment earlier, the customer sees a friendly "sorry, that time was just taken — please pick another" and the list of free times again. **Two bookings in one time can never happen.**
- If the customer taps Confirm twice, they see the confirmation, not "just taken": when the time is already booked under the same phone number (digits only), it counts as theirs.
- If a field is wrong, the customer is told what to fix, in plain words, with its own message for each problem, and keeps what they already typed.
- A customer can hold only one upcoming booking per phone number (A16); a second one gets a friendly "you already have a booking on [day] at [time] — call the shop to change it". A hidden form field that people never fill in quietly turns away automated spam.
- The page says, in one short line, that the name and phone number are only used for the booking (A9).

### Exact booking rules
- **Times:** slots start at opening time and follow every 30 minutes; a slot is offered only if it ends by closing time (with 9:00–18:00: 9:00 … 17:30).
- **Window:** "the next 14 days" means today plus the 13 days after it, in shop time.
- **Notice:** a time is offered only if it starts at least 60 minutes from now — exactly 60 minutes counts (A3).
- **Time zone:** `config.ts` holds a named time zone (placeholder `Europe/London` until the owner confirms the real one, A7). "Now" is converted to shop time before any comparison. Opening hours never fall in the night-time clock change, so no special handling is needed — but a test runs on a clock-change date to prove it.
- **Name:** 1–60 characters after trimming spaces.
- **Phone:** 6–20 digits; only digits, spaces, `+`, `-` and brackets allowed (A11). Compared by digits only.

### Barber's page (private)
- The barber can sign in with one password, and stays signed in on their own phone (A6), so they are not typing it all day. After 5 wrong tries in a row, the login waits 15 minutes before accepting another try (A17).
- The barber can see today's list: every slot of today in shop time, in order, past ones greyed, showing who booked it (name, phone number) or that it is free or closed. On a closed day it says "Shop closed today". Any active booking outside today's generated slots (for example after the hours changed) is still shown, so no real booking is ever hidden.
- The barber can move to any other day in the 14-day window and see the same list for that day.
- The barber can tap a phone number to call the customer (A5).
- The barber can cancel a booking, after a "are you sure?" step; the time becomes free again for others (A4).
- The barber can close a free time (for example a lunch break or an errand), so nobody can book it; and re-open it. Closing a time a customer just booked shows "that time was just booked". Re-open only affects closed times; cancel only affects bookings.
- The barber can close a whole day (holiday, sick day) in one tap; existing bookings on that day stay and are listed, with a reminder to call those customers.
- The barber can sign out.

### General
- Everything works on a phone first; also fine on a computer.
- Plain, friendly wording everywhere. No technical words, no error codes on screen.
- Opening hours and haircut length are set once, at setup (A1); changing them is a small job for the assistant until the barber gets a screen for it in v1.0.

### Out of scope (for now)
- Payments of any kind.
- Customer accounts or sign-in.
- Text-message or email reminders (they usually cost money — would need the owner's yes on a paid service).
- More than one chair, more than one barber, different services or lengths.
- Customers cancelling their own booking online (they call or message the shop) — candidate for v2.0.
- A way to reset the password from the page — if it is forgotten, the assistant sets a new one (see the barber's how-to note).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (link shared with regulars, not advertised); private barber's page
- **Sign-in:** the owner only, one password; customers never sign in
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none beyond the free hosting (Cloudflare) — no SMS, email or payment services
- **Scale:** about 30 regular customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; losing old, past bookings is acceptable. MVP backup = the database's built-in restore-to-an-earlier-point (how far back it goes is checked at go-live, A13)
- **Regulated:** no special regulation; ordinary privacy law applies to names and phone numbers (A9)
- **Proof command:** none yet — the first story creates it as `npm test` and a CI workflow that runs it on every push (owner's standing yes, A14)

## Tech Stack

Chosen for: **zero running cost**, no server to look after, bookings that survive restarts, and nothing that falls asleep. See `docs/decisions.md` for the why.

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML + a little CSS, rendered by the server | No front-end framework; works on any phone, fast on a weak connection |
| Server | Cloudflare Workers (TypeScript) | Free plan; nothing to keep running or patch |
| Database | Cloudflare D1 (SQLite) | Free plan; data persists; a database rule makes double booking impossible |
| Owner sign-in | One password (at least 12 characters — a three-word phrase is fine), kept only as a salted PBKDF2 hash (Web Crypto) in a Cloudflare secret; signed cookie | No user table, no accounts |
| Tests | Vitest with Cloudflare's Workers test pool | `npm test` — the proof command |
| CI | GitHub Actions running `npm test` | Free for this size |
| Hosting | Cloudflare free plan, `*.workers.dev` address | A custom web address costs money — only on the owner's yes (A8) |

Free-plan limits as understood at setup (to re-check at go-live, A13): far beyond a few hundred page views a day.

## System Design Preferences

- **Server-rendered pages, plain forms.** Every action is an ordinary form post; works without JavaScript.
- **One small codebase:** a handful of files in `src/`, no framework.
- **All times in the shop's local time zone** (A7), stored as local date-time text like `2026-12-21T09:30`.
- **The database is the referee for double booking** — a unique rule on the time, not a check in code.
- **Naming:** kebab-case file names, camelCase in code.
- **Wording lives in one file** (`src/copy.ts`) so it can be changed without hunting.

## Routes

| Method & path | Who | What |
|---|---|---|
| `GET /` | anyone | Booking page: free times for the next 14 days |
| `POST /book` | anyone | Book a time (`slot`, `name`, `phone`) → confirmation, or friendly error |
| `GET /owner/login` · `POST /owner/login` | barber | Password page · check password, set cookie |
| `POST /owner/logout` | barber | Sign out |
| `GET /owner?day=YYYY-MM-DD` | barber (signed in) | The list for a day (today if no day given) |
| `POST /owner/cancel` | barber (signed in) | Cancel a booking (`id`) |
| `POST /owner/close` · `POST /owner/reopen` | barber (signed in) | Close / re-open a free time (`slot`) |
| `POST /owner/close-day` · `POST /owner/reopen-day` | barber (signed in) | Close / re-open every free time of a day (`day`) |

Every `/owner` route except the login page sends a signed-out visitor to the login page. Every `POST /owner/*` checks that the request came from this site (origin check).

## Project Structure

```
barbershop/
├── src/
│   ├── index.ts          # Entry point: routing
│   ├── slots.ts          # Opening hours → list of times; which are free
│   ├── bookings.ts       # Book, cancel, close, reopen (database calls)
│   ├── auth.ts           # Password check, signed cookie
│   ├── pages.ts          # HTML for every page
│   ├── copy.ts           # All customer- and barber-facing wording
│   └── config.ts         # Opening hours, haircut length, time zone, days ahead
├── migrations/
│   └── 0001_init.sql     # Database tables
├── test/                 # Vitest tests (the proof command)
├── .github/workflows/test.yml
├── wrangler.toml         # Cloudflare settings (no secrets in it)
├── package.json
└── docs/                 # The project's memory
```
