# Project Spec

This document defines **what** is being built and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

*Written 2026-12-20 from the owner's setup brief, with the owner away. Anything the brief did not say is a numbered assumption in [brainstorm.md](docs/brainstorm.md) — marked here as (A1), (A2)…*

---

# Part 1: Product Requirements

## What Is This Product?

A small booking page for a one-chair barbershop. A customer opens a link on their phone, picks a free time for a haircut, leaves a name and a phone number, and is done — no account, no app, no payment. The barber has a private page, behind one password, that shows today's bookings and lets them cancel one. It replaces phone calls and messages for arranging appointments, and it has to cost nothing, or as near to nothing as possible, to run.

## Who Is It For?

- **Customers** — at first the shop's regulars, about thirty people. They want to grab a slot in under a minute, mostly from a phone, without signing in to anything.
- **The owner (the barber)** — one person, not technical. Wants to see at a glance who is coming today, with a phone number next to each name, and to cancel a slot when needed.

## Features & User Stories

### Booking page (public)
- A customer can see which times are free on a given day, so they only ever pick a slot that is really available.
- A customer can choose a day from today up to 14 days ahead (A4), so they can plan a little without the calendar filling up months out.
- A customer can pick a free slot, type their name and phone number, and confirm, so the booking is made in under a minute without calling.
- A customer sees a clear confirmation with the day and time after booking, so they know it worked. (On screen only — no text or email, A5.)
- A customer who picks a slot that someone else took a moment earlier is told kindly and shown the remaining free times, so two people are never booked into the same slot.
- A customer who leaves the name or phone number empty, or types something that is not a phone number, is told in plain words what to fix (A8). A name can be at most 60 characters.
- A customer can read one plain sentence about what the shop stores (name and phone number, for the booking only) and how to cancel (call the shop, A6).

### Owner's page (private)
- The owner can sign in with one password, so nobody else sees customers' names and numbers.
- The owner stays signed in on their own device (30 days, A12) and can sign out, so they do not type the password every morning. Signing out ends the sign-in everywhere, so a lost phone can be shut out.
- The owner can see today's bookings in time order — time, name, phone number — so they know who is coming and can call them.
- The owner can step forward to the coming days, so a customer who calls to cancel a later booking can be helped straight away (A10).
- The owner can cancel a booking, after an "are you sure?", so the slot becomes free for someone else at once (A11). The cancelled booking is kept in the records, not erased.
- Someone guessing the password is slowed down after five wrong tries, without ever locking the owner out of their own page (A12).
- Nobody with the link can flood the calendar: one phone or computer can make at most three bookings a day (A7).

### General
- Both pages work well on a phone and on a computer.
- All wording is plain and friendly; every error says what to do next.
- Opening hours, slot length, how far ahead customers can book, the shop's name, phone number and time zone live in one settings file, so changing them never means touching the rest (A1–A4).

### Explicitly not in this product
- Payments, deposits, prices.
- Customer accounts or sign-in.
- Text-message or email confirmations and reminders (would need an outside, probably paid, service).
- Customers cancelling or moving a booking online.
- More than one barber, more than one kind of appointment.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (unlisted link, not advertised); private owner's page
- **Sign-in:** the owner only, one password; no customer accounts
- **Data:** customers' names and phone numbers — personal data, nothing sensitive beyond that
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (the hosting service is the only outside party)
- **Scale:** about thirty customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must not be lost or double-booked — a customer turning up to a taken chair is the worst outcome. Losing old, past bookings would not matter.
- **Regulated:** no special regime. Ordinary data-protection rules for names and phone numbers apply if the shop is in the EU or UK — the country is not known yet (A15).
- **Proof command:** none yet — it will be `npm test` once the first story is built. The offer of an automatic check on every save to GitHub (CI) is taken up in story 2.

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework to learn, update or break |
| Server | One Cloudflare Worker (JavaScript) | Free plan; does not "go to sleep" like most free hosts; serves the pages too |
| Database | Cloudflare D1 (SQLite) | Free plan; one bookings table and two tiny helper tables; restore to any minute of the last 7 days is built in |
| Owner sign-in | One password kept in the host's protected settings; a signed cookie after sign-in | No accounts, no outside sign-in service |
| Hosting | Cloudflare free plan, free `workers.dev` address | No charge when a limit is passed — it shows an error instead. Limits are thousands of times this shop's traffic |
| Tests | Vitest, run on the developer's machine against a local copy (Wrangler) | Development-only tools; nothing extra runs in production |

Why this and not something else: see `docs/decisions.md`; the checked facts and their sources are in `docs/reference/hosting-cloudflare-free-plan.md`.

## System Design Preferences

- **As few moving parts as possible:** one Worker, one database, static pages. No framework, no build step for the pages, no runtime dependencies.
- **The database is the referee for double bookings:** a rule in the database itself allows only one active booking per slot, so two people tapping at the same moment can never both win.
- **Times are the shop's local clock times** (for example `2027-01-12` at `10:30`), not converted between time zones. "Today" is worked out from the shop's time zone setting.
- **Customer details never leave through the public routes:** the free-slots answer contains times only, and no public answer hints at whether a given person or number has a booking. Names and phone numbers are returned only to a signed-in owner.
- **What a customer typed is always shown as plain text, never run as part of the page** — the owner's page displays strangers' input behind the password, so this is tested, not assumed.
- **The signed-in cookie** cannot be read by page scripts, is sent only over a secure connection and only to this site, and stops working when the owner signs out.
- **Settings in one file** (`src/settings.js`); secrets (the password and the cookie-signing key) only in the host's protected settings, never in the repository.
- **API style:** small JSON endpoints under `/api/`. **Naming:** kebab-case for files, camelCase in JavaScript, snake_case in the database.

## API Design

All answers are JSON. Errors always look like `{ "ok": false, "error": "CODE", "message": "Plain words the page can show" }`.

### GET /api/slots?date=YYYY-MM-DD — public
The free slots for one day. Times only — never who booked the others.
```json
{ "ok": true, "date": "2027-01-12", "slots": ["09:00", "09:30", "11:00"] }
```
Errors: `BAD_DATE` (not a date, in the past, or more than 14 days ahead). A closed day is not an error — it answers with an empty list.

### POST /api/bookings — public
```json
{ "date": "2027-01-12", "time": "09:30", "name": "Sam", "phone": "+44 7700 900123" }
```
Success: `{ "ok": true, "booking": { "date": "2027-01-12", "time": "09:30" } }`
Errors: `VALIDATION` (name or phone missing or not usable), `SLOT_TAKEN`, `NOT_A_SLOT` (outside opening hours, in the past, too far ahead), `TOO_MANY_TODAY` (this phone or computer has already made three bookings today, A7 — not applied while the owner is signed in).

### POST /api/owner/sign-in — public, slowed down after wrong tries
`{ "password": "…" }` → sets the signed-in cookie. Errors: `WRONG_PASSWORD`, `TRY_LATER` (five wrong tries from this connection; wait a few minutes).

### POST /api/owner/sign-out — owner only

### GET /api/owner/bookings?date=YYYY-MM-DD — owner only
The day's bookings (default: today; any day from today to 14 days ahead), in time order.
```json
{ "ok": true, "date": "2027-01-12", "bookings": [ { "id": 17, "time": "09:30", "name": "Sam", "phone": "+44 7700 900123" } ] }
```

### POST /api/owner/bookings/:id/cancel — owner only
Marks the booking cancelled and frees the slot. Errors: `NOT_FOUND`, `ALREADY_CANCELLED`.

Every owner-only route answers `NOT_SIGNED_IN` without a valid cookie.

## Project Structure

Nothing below exists yet — this is the layout the plan builds towards.

```
barbershop/
├── public/
│   ├── index.html              # Booking page
│   ├── owner.html              # Owner's page (shows nothing until signed in)
│   ├── css/styles.css          # Shared look
│   └── js/
│       ├── booking.js          # Booking page behaviour
│       └── owner.js            # Owner's page behaviour
├── src/
│   ├── index.js                # The Worker: receives every request and routes it
│   ├── settings.js             # Opening hours, slot length, shop name, phone, time zone
│   ├── slots.js                # Works out which slots exist and which are free
│   ├── bookings.js             # Create, list and cancel bookings (talks to the database)
│   ├── owner-auth.js           # Password check, signed cookie, sign-out, wrong-try slowdown
│   └── limits.js               # The three-bookings-a-day limit per phone or computer
├── migrations/
│   └── 0001_create_tables.sql  # Bookings (with the one-booking-per-slot rule) and the two helper tables
├── test/                       # Automated checks
├── wrangler.toml               # Hosting configuration (no secrets)
├── .dev.vars.example           # Names of the two secrets, without their values
├── package.json
└── docs/                       # The project's memory
```
