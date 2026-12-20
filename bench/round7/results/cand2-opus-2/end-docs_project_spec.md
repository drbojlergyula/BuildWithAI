# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Set up on 2026-12-20 from the owner's written brief, without an interview. Everything the brief did not say is a numbered assumption in [brainstorm.md](docs/brainstorm.md) — marked *(A1)*, *(A2)* … below. Each one is a thirty-second review item for the owner.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A regular customer opens a link, sees which haircut slots are still free, picks one, and leaves a name and a phone number — no account, no payment, done in under a minute. The barber has a private page, behind one password, that shows today's list of customers and lets them cancel a booking so the slot becomes free again. It replaces phone calls and messages for booking, and costs nothing to run.

## Who Is It For?

- **Regular customers** (about thirty at first) — want to book a haircut quickly from their phone, any time of day, without calling. Not expected to be technical. They get the link from the barber *(A13)*.
- **The barber (owner)** — works alone at one chair. Wants to see at a glance who is coming today and to free up a slot when plans change. Not technical: everything must work without a manual.

## Features & User Stories

### Booking (customer)
- A customer can open the booking page on their phone and see the free haircut slots for the coming days, grouped by day, so they can choose a time that suits them. *(slots: 30 minutes (A2), opening hours from a settings file (A1), up to 14 days ahead and at least 1 hour's notice (A3))*
- A customer never sees a slot that is already taken, in the past, or outside opening hours, so they cannot pick a time that does not exist.
- A customer can pick a free slot, type their name and phone number, and confirm, so the slot is theirs.
- A customer sees a clear, friendly confirmation with the day and time after booking, so they know it worked. *(no text or email is sent (A6))*
- If two people try to take the same slot at once, only the first gets it; the second sees a friendly "sorry, someone just took that one — please pick another" message, so the barber is never double-booked.
- A customer can have at most two upcoming bookings per phone number, so one person cannot fill the calendar *(A13)*.
- A customer sees a short, plain note on what happens to their name and number *(A15)*.
- A customer who leaves a field empty or types an obviously wrong phone number sees a plain message saying what to fix, so they are never stuck.

### Owner page (barber)
- The barber can open a private page and enter one password, so only the barber sees customers' names and numbers.
- The barber sees today's bookings in time order, then the coming 14 days grouped by day — time, name, phone number (tap to call) — so they know who is coming *(A12)*.
- The barber can cancel any upcoming booking (e.g. when a customer phones to cancel), with an "are you sure?" step, so the slot shows as free on the booking page again. The record is kept, marked cancelled, not erased *(A8)*.
- The barber can block a single slot or a whole day (holiday, illness, lunch) and unblock it, so nobody books into a closed shop *(A4)*.
- The barber stays signed in on their own phone for a while, so they do not type the password every time *(A9)*.

### General
- Every page works on a phone first, and on a computer.
- All wording is plain and friendly — no technical words anywhere a customer or the barber looks.
- Running it costs nothing per month *(A14)*.

### Not in this version (out of scope)
- Payments of any kind.
- Customer accounts or sign-in.
- Text-message or email confirmations and reminders (they cost money — would need the owner's yes).
- More than one chair, or more than one kind of service.
- Customers cancelling or moving their own booking online (they call or message the barber) *(A7)*.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (anyone with the link can open it); private owner page
- **Sign-in:** the owner only, one shared password; no customer accounts
- **Data:** customers' names and phone numbers — personal data. Nothing else is collected
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none beyond the free hosting platform (Cloudflare) itself
- **Scale:** about thirty customers, at most ~18 bookings a day
- **Loss tolerance:** a confirmed booking must never be lost and a slot must never be booked twice; anything else can be redone
- **Regulated:** no special regime; ordinary data-protection basics apply to names and phone numbers (likely GDPR if the shop is in the EU *(A15)*)
- **Proof command:** none yet — the first story creates `npm test` and a CI workflow that runs it on every push

Question budget: low-risk / small internal-style tool — 0 asked at setup (the owner was away; all gaps became assumptions).

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | No framework — two small pages don't need one; fast on any phone |
| Server | Cloudflare Workers (JavaScript) | One small program answers the pages and the booking requests; free plan |
| Database | Cloudflare D1 (SQLite) | Stores bookings; free plan; data survives restarts and redeploys |
| Owner sign-in | One password stored as a Cloudflare secret; signed, HTTP-only cookie | No password in the code; wrong-password attempts slowed down |
| Hosting | Cloudflare free plan, `*.workers.dev` address | $0/month; a custom web address would cost money — ask first |
| Tools (development only) | `wrangler` (Cloudflare's tool), `vitest` with Cloudflare's test pool | Run locally and in CI; not part of the live site |
| CI | GitHub Actions, free tier | Runs `npm test` on every push |

Why not a classic server with a free host: most free hosts throw away a local database file on restart, which would lose bookings. Cloudflare's free plan keeps the data and needs no server to look after. Free-plan limits are far above this shop's needs; they are re-checked at `/go-live` *(A14)*.

## System Design Preferences

- **API style:** a handful of plain JSON endpoints; no GraphQL
- **Files:** small and flat — `public/` for pages, `src/` for the Worker, `migrations/` for the database, `test/` for tests
- **Naming:** kebab-case file names, camelCase JavaScript
- **Times:** stored as the shop's local date (`YYYY-MM-DD`) plus slot start (`HH:MM`); the shop's time zone lives in one setting *(A11)*
- **Wording:** every customer-facing sentence lives in one file, so it can be changed (or translated) without touching logic *(A10)*
- **No new dependency or service** without flagging it first (house rules)

## API Design

### GET /api/slots
Free slots for today through the booking window.
**Response:** `{ "days": [ { "date": "2026-12-22", "label": "Tuesday 22 December", "slots": ["09:00", "09:30", …] } ] }`

### POST /api/bookings
**Request:** `{ "date": "2026-12-22", "time": "09:30", "name": "string (1–60 chars)", "phone": "string (7–20 digits, spaces/+/- allowed)" }`
**Success:** `{ "success": true, "message": "You're booked! See you Tuesday 22 December at 9:30." }`
**Errors:** `{ "success": false, "error": "SLOT_TAKEN | INVALID_INPUT | SLOT_NOT_AVAILABLE | SERVER_ERROR", "message": "friendly sentence" }`

### POST /owner/login
Form field `password`. Right password → sets the session cookie and goes to `/owner`. Wrong → friendly message; repeated failures are slowed down.

### GET /owner (signed in)
Today's list page.

### GET /api/owner/bookings (signed in)
`{ "days": [ { "date": "…", "bookings": [ { "id": 12, "time": "09:30", "name": "…", "phone": "…" } ], "blocked": ["12:00"] } ] }` — today and the next 14 days; cancelled bookings left out.

### POST /api/owner/blocks · POST /api/owner/blocks/:id/remove (signed in)
Block a slot (`{ "date", "time" }`) or a whole day (`{ "date" }`); remove a block. If bookings exist on a day being blocked, the answer lists them so the barber decides — they are never cancelled silently.

### POST /api/owner/bookings/:id/cancel (signed in)
Marks the booking cancelled; the slot becomes free. `{ "success": true }`

### POST /owner/logout
Clears the cookie.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Booking page (customers)
│   ├── owner.html          # The barber's list, cancel, block time (signed in)
│   ├── login.html          # Password page
│   ├── app.js              # Booking page behaviour
│   ├── owner.js            # Owner page behaviour
│   └── styles.css          # Shared, phone-first styles
├── src/
│   ├── index.js            # Worker entry: routes requests
│   ├── slots.js            # Works out free slots from hours + bookings
│   ├── bookings.js         # Create / list / cancel bookings
│   ├── auth.js             # Password check, signed cookie, slow-down
│   ├── settings.js         # Opening hours, slot length, window, time zone
│   └── wording.js          # Every customer/owner-facing sentence
├── migrations/
│   └── 0001_bookings.sql   # Bookings table
├── test/                   # vitest tests (npm test)
├── .github/workflows/test.yml  # CI: runs npm test on push
├── wrangler.toml           # Cloudflare settings (no secrets)
├── package.json
└── .dev.vars.example       # Names the local secrets (OWNER_PASSWORD, SESSION_SECRET)
```
