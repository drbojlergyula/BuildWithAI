# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Written on 2026-12-20 from the owner's written brief, without an interview, and tightened after the first advisor review. Anything the brief did not say is a numbered assumption in `docs/brainstorm.md` (A1–A17) — marked here as *(A#)*.

---

# Part 1: Product Requirements

## What Is This Product?

A small booking page for a one-chair barbershop. A customer opens the page on their phone, picks a free time slot for a haircut, leaves their name and phone number, and the slot is theirs — no phone call, no account, no payment. The barber has a private page, behind one password, that shows today's bookings and lets them cancel a slot, which makes it free again. It starts with about thirty regulars, and it must cost as close to nothing as possible to run.

## Who Is It For?

- **Customers (the regulars)** — about thirty people who already know the shop. They want to grab a time in under a minute, from their phone, without creating an account or talking to anyone.
- **The barber (the owner)** — works alone at one chair, is not technical. Wants to glance at today's list between cuts and cancel a slot when plans change. Must never need a manual.

## Features & User Stories

### Booking (public page)
- A customer can see the free haircut slots for the coming days *(14 days ahead, A3)*, grouped by day, so they can pick a time that suits them.
- Slots that are already taken, in the past, or outside opening hours are never offered *(opening hours A1, 30-minute slots A2)*, so a customer cannot pick a time the barber cannot do.
- A customer can pick a slot and leave their name and phone number, and book it with one button, so they do not need to call.
- After booking, the customer sees a friendly confirmation with the day, the time and the shop's phone number to call or text if they need to cancel *(A6)*, plus an "Add to my calendar" button, so they know it worked and will not forget.
- One phone number can hold at most 2 future bookings *(A4)*, so nobody can fill the fortnight by mistake or on purpose.
- If two people try to take the same slot at once, only one gets it; the other sees a friendly "Sorry, someone just took that time — please pick another" and the list refreshes. A slot is never double-booked.
- If something is missing or wrong (no name, an unusable phone number), the customer sees a plain message saying what to fix, and nothing they typed is lost.

### The barber's page (private)
- The barber can open their page and enter one password, and stays signed in on that phone *(for 30 days, A11)*, so they do not type it between every customer.
- The barber sees today's bookings first, in time order — time, name, phone number (tap to call) — so they know who is next; below that, the next 14 days *(A8)*.
- The barber can cancel any upcoming booking with one tap plus an "Are you sure?" confirmation; the slot becomes free on the public page at once. The booking is kept, marked cancelled, not erased *(A9)*.
- Right after cancelling, the page shows "Let [name] know" with Text and Call buttons that open the barber's own phone, so nobody turns up to a closed door *(A7)*.
- The barber can close a whole day or block some hours (day off, holiday, lunch); those times stop being offered, and any bookings already inside them are listed so the barber can let those customers know.
- Repeated wrong passwords are slowed down, so nobody can guess their way in.
- The barber can sign out.
- Anyone without the password sees only the sign-in box — never a name or a phone number.

### General
- Works well on a phone first; also fine on a computer.
- Plain, friendly wording everywhere — like the barber talking, never like a computer. *(English, A13)*
- Every page has a visible, friendly error state if something goes wrong.
- No payments, no customer accounts, no text messages or emails sent *(A7)*.

### Out of scope (for now)
- Payments or deposits of any kind.
- Customer sign-in or customer accounts.
- Several barbers, several chairs, or different service lengths.
- Automatic reminders (SMS costs money — ask first; see brainstorm).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private barber's page behind one password
- **Sign-in:** the owner only — one shared password, no customer accounts
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (only the free hosting platform itself)
- **Scale:** about 30 regular customers, at most a few dozen bookings a week
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; a cancelled one must stay cancelled
- **Regulated:** no special regime; ordinary privacy law for names and phone numbers applies (short privacy note and old-booking clean-up planned, A14)
- **Proof command:** none yet — the first story creates it (`npm test`); CI to run it on every push is planned in that story (owner's yes, A15)

## Tech Stack

*Chosen for "as cheap as possible": every piece runs on a free tier, with nothing to keep a server alive for. A16 records the alternative if the owner prefers otherwise.*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | No framework; tiny, fast on a phone |
| Server | Cloudflare Workers (JavaScript) with the small `hono` router | Free plan; does not "fall asleep" like some free hosts |
| Database | Cloudflare D1 (SQLite) | Free plan; bookings survive restarts and redeploys |
| Barber sign-in | One password, kept as a secret on the host (stored hashed); signed session cookie | No user accounts |
| Local running and tests | `wrangler` (runs the whole thing on the computer, with a local database) + `vitest` | `npm test` is the proof command |
| Hosting | Cloudflare free plan, on the free `*.workers.dev` address | A custom web address costs money — ask first (A12) |

Free-plan limits and terms must be re-checked at `/go-live` before anything is put online (A16).

## System Design Preferences

- **One small app:** the Worker serves both pages and the few actions they call. No separate frontend build.
- **The database decides double-booking:** a uniqueness rule on the slot's start time among active bookings, not just a check in code.
- **Times:** stored as the shop's local date and time plus one timezone setting (A10), so "today" always means the barber's today.
- **Opening hours, the shop's phone number and the timezone live in one small settings file** (A1) that a non-technical owner can ask the assistant to change. One-off closures are made from the barber's page instead.
- **Naming:** kebab-case file names, camelCase in JavaScript.
- **Wording lives in one place** (`src/copy.js`), so the tone stays consistent and is easy to change.

## API Design

All responses are JSON unless noted; every error carries a plain-English `message` the page shows as-is.

### GET /api/slots
Free slots for the next 14 days. → `{ "days": [ { "date": "2026-12-22", "label": "Tuesday 22 December", "slots": ["09:00", "09:30", …] } ] }`

### POST /api/bookings
Body `{ "date": "2026-12-22", "time": "09:30", "name": "string", "phone": "string" }`.
- Success `201` → `{ "success": true, "message": "You're booked for Tuesday 22 December at 9:30. See you then! Need to cancel? Call or text the shop." }`
- `409 SLOT_TAKEN`, `400 VALIDATION_ERROR` (which field and what to fix), `500 SERVER_ERROR` → `{ "success": false, "error": "…", "message": "…" }`

### POST /owner/login · POST /owner/logout
Form posts. Login sets a signed, `HttpOnly`, `Secure`, `SameSite=Lax` session cookie on the right password; a wrong one shows "That's not the right password." Repeated failures are slowed down.

### GET /owner
The barber's page (HTML). Without a valid session: the sign-in box only. With one: today's bookings, then the next 14 days, and the blocked times.

### POST /owner/blocks · POST /owner/blocks/:id/remove
Session required. Block a whole day or a time range (`date`, optional `from`/`to`, optional note); remove a block. The response lists any existing bookings inside the blocked time.

### GET /api/bookings/:ref/calendar.ics
The calendar file for a just-made booking (reached only through the confirmation, using an unguessable booking reference).

### POST /owner/bookings/:id/cancel
Session required. Marks the booking cancelled; the slot is free again. Returns to `/owner` with "Cancelled — that time is free again."

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Booking page: free slots, name + phone form, confirmation
│   ├── styles.css          # Shared, phone-first styles
│   └── booking.js          # Loads slots, sends the booking, shows messages
├── src/
│   ├── index.js            # Worker entry: routes (hono)
│   ├── settings.js         # Opening hours, slot length, days ahead, timezone
│   ├── slots.js            # Works out free slots from opening hours + bookings
│   ├── bookings.js         # Create / list / cancel bookings in the database
│   ├── blocks.js           # Days off and blocked hours
│   ├── owner-auth.js       # Password check and session cookie
│   ├── owner-page.js       # Renders the barber's page (HTML)
│   └── copy.js             # All customer- and barber-facing wording
├── migrations/
│   ├── 0001_bookings.sql   # The bookings table
│   └── 0002_blocks.sql     # Blocked days and hours
├── test/                   # vitest tests — run with `npm test`
├── .github/workflows/ci.yml # Runs `npm test` on every push
├── wrangler.toml           # Cloudflare settings (no secrets in it)
├── .dev.vars.example       # Lists the local secrets needed (never the real ones)
└── package.json
```
