# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](architecture.md).

> Set up on 2026-12-20 from the owner's written brief, without an interview. Every guess made on the owner's behalf is numbered in [brainstorm.md](brainstorm.md) under *Assumptions made at setup* — references like **(A3)** below point to that list.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. Today regular customers have to phone or drop in to get a haircut slot. With this, a customer opens a simple web page on their phone, sees which times are still free, picks one, and leaves their name and phone number — no account, no app, no payment. The barber has a private page, behind one password, showing today's appointments in order, and can cancel a slot, which frees it for someone else. It must cost as close to nothing as possible to run, and every word on it should sound like the barber talking: plain and friendly.

## Who Is It For?

- **Customers** — about thirty regulars at first. They want to grab a slot in under a minute from their phone, without signing up for anything. Not necessarily comfortable with technology.
- **The barber (owner)** — runs the shop alone and is not technical. Wants to glance at the phone between cuts and see who is next, and to cancel a slot when plans change.

## Features & User Stories

### Booking (public page)
- A customer can open the booking page and see the free haircut slots for the next 14 days, grouped by day, so they can pick a time that suits them. **(A1–A3)**
- Taken slots, blocked slots, past slots, slots starting within the next hour and closed days are never offered, so a customer can never pick a time that will not work.
- A customer can pick a slot, type their name and phone number, and confirm in under a minute, so they do not need to phone the shop.
- A customer sees a clear "You're booked" screen with the day and time, so they know it worked and can take a screenshot. **(A6)**
- If two customers try to take the same slot at the same moment, only one gets it; the other sees a friendly "Sorry, someone just took that time — please pick another" and the free times again.
- If a name or phone number is missing or clearly wrong, the customer sees what to fix, in plain words, and nothing they typed is lost. **(A5)**
- A phone number can hold at most two future bookings, so nobody fills the diary by accident. (It does not stop someone typing different numbers — acceptable for thirty regulars.) **(A9)**
- The booking page shows the shop's phone number and the line "Need to cancel? Just give us a ring.", so customers know what to do. **(A7)**
- The booking page says in one sentence that the name and number are used only for the appointment and are not shared. **(A13)**

### The barber's page (private)
- The barber can sign in with one password and stay signed in on their phone for 30 days, so they do not have to type it every day. **(A11)**
- Repeated wrong passwords from the same visitor pause sign-in for that visitor for 15 minutes, so nobody can guess it — and nobody can lock the barber out. **(A11)**
- The barber sees today's appointments in time order — time, name, and phone number as a tap-to-call link — so they know who is next and can ring someone. **(A8)**
- The barber can step to other days (up to 14 days ahead), so a customer who rings to cancel Thursday can be found. **(A16)**
- The barber can cancel an appointment with one tap plus an "Are you sure?" step; the slot becomes free on the booking page straight away, and the cancelled booking stays visible (greyed out) on the list. **(A7)**
- The barber can block a single time (for a phone or walk-in customer) or a whole day (sick, day off), and undo it, so the booking page never offers a time that is already taken. Bookings already on a blocked day are listed so the barber can ring them. **(A16)**
- The barber can sign out.
- A visitor who is not signed in can never see names or phone numbers.

### General
- Everything works well on a phone first, and on a computer too.
- Every screen has a visible, friendly message when something goes wrong (no blank pages, no technical error text).
- Wording is plain and friendly — like the barber talking, never like a computer.

### Not in this version (on purpose)
Payments; customer accounts; text or email messages; several barbers or chairs; different services with different lengths; customers cancelling online. See the plan in [project_status.md](project_status.md) for what comes later.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page on the internet; private owner page behind a password
- **Sign-in:** the owner only, one shared password; customers never sign in
- **Data:** customers' names and phone numbers — personal data (small amount, ~30 people)
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none at runtime; the hosting platform (Cloudflare, free plan) is the only outside service
- **Scale:** ~30 customers, a few bookings a day, one owner
- **Loss tolerance:** a confirmed booking must never be lost or silently double-booked; losing the list would mean customers turning up unexpected
- **Regulated:** no special regulation; personal data handled with ordinary care (privacy note, owner-only access, removal of old data planned for v1.0)
- **Proof command:** `npm test` (created by story 1; runs automatically on every push via a free GitHub Actions check — taken as yes under the owner's standing instruction, needs a GitHub account, see **(A15)**)

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | No framework — two small pages; fast on any phone |
| Server | One Cloudflare Worker (JavaScript) | Free plan covers 100,000 requests a day — far beyond this shop |
| Database | Cloudflare D1 (SQLite) | Free plan; one small database; enforces "one booking per slot" itself |
| Owner sign-in | One password stored as a Cloudflare secret; signed session cookie | No sign-in service needed |
| Tests | Vitest with Cloudflare's Workers test pool | Runs the real Worker and database locally |
| Automatic checks | GitHub Actions, free | Runs `npm test` on every push |
| Hosting | Cloudflare Workers, free plan, free `*.workers.dev` address | $0/month; owner needs a free Cloudflare account **(A10)** |

**Why this stack:** it is the cheapest arrangement that still keeps bookings safely in a real database. Free plans elsewhere either have no lasting storage (bookings would vanish on restart) or sleep and wake slowly. Development tools (`wrangler`, `vitest`) are development-only; the live page itself has no outside libraries.

## System Design Preferences

- **API style:** a handful of small JSON endpoints, called by the two pages
- **Time:** every slot is stored as the shop's local date and start time (`2026-12-22`, `09:30`); the shop's time zone is one setting **(A4)**
- **Opening hours and slot length:** one settings file in MVP (`src/config.js`); moved to an owner-editable page in v1.0 **(A1, A2)**
- **Cancelling never deletes:** a cancelled booking keeps its row with `status = 'cancelled'`; only an active booking blocks its slot
- **Wording:** all customer-facing text lives in the page files, written in plain friendly English; error responses carry a human message the page can show as is
- **Files:** kebab-case file names; camelCase in JavaScript
- **No dependencies at runtime** — anything new needs a flag to the owner first (house rules)

## API Design

All responses are JSON. Errors look like `{ "ok": false, "error": "CODE", "message": "Friendly words to show" }`.

### GET /api/slots
Free slots for the next 14 days. Public. Never returns names or numbers.
```json
{ "ok": true, "days": [ { "date": "2026-12-22", "label": "Tuesday 22 December", "slots": ["09:00", "09:30", "10:30"] } ] }
```

### POST /api/bookings
Book a slot. Public.
```json
{ "date": "2026-12-22", "time": "09:30", "name": "Sam", "phone": "07700 900123" }
```
Success: `{ "ok": true, "date": "2026-12-22", "time": "09:30", "label": "Tuesday 22 December at 9:30" }`
Errors: `INVALID_INPUT` (what to fix), `SLOT_TAKEN`, `SLOT_NOT_AVAILABLE` (closed, past, too soon, too far), `TOO_MANY_BOOKINGS`.

### POST /api/owner/login
`{ "password": "..." }` → sets a signed, `HttpOnly`, `Secure`, `SameSite=Strict` cookie valid 30 days. Errors: `WRONG_PASSWORD`, `TOO_MANY_TRIES`.

### POST /api/owner/logout
Clears the cookie.

### GET /api/owner/bookings?date=YYYY-MM-DD
Owner only (cookie). Defaults to today. Returns active and cancelled bookings for that day, in time order.

### POST /api/owner/bookings/:id/cancel
Owner only. Marks the booking cancelled; the slot is free again. Cancelling twice is harmless.

### POST /api/owner/blocks · DELETE /api/owner/blocks/:id
Owner only. Block one time (`{ "date": "2026-12-22", "time": "09:30" }`) or a whole day (`{ "date": "2026-12-22" }`), or undo a block. Creating a block returns the active bookings it overlaps so the page can list them. `GET /api/owner/bookings` also returns that day's blocks.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Booking page (customers)
│   ├── owner.html          # The barber's page (sign-in + today's list)
│   └── styles.css          # Shared, phone-first styles
├── src/
│   ├── index.js            # Worker entry: routes requests
│   ├── config.js           # Opening hours, slot length, time zone, shop phone
│   ├── slots.js            # Works out which slots exist and which are free
│   ├── bookings.js         # Create and cancel bookings
│   ├── blocks.js           # Block / unblock a time or a day
│   └── owner-auth.js       # Password check, session cookie, sign-in pause
├── migrations/
│   └── 0001_create_tables.sql   # bookings, blocks, login_attempts tables
├── test/                   # Vitest tests (run with npm test)
├── .github/workflows/test.yml   # Runs npm test on every push
├── wrangler.toml           # Cloudflare settings (no secrets)
├── package.json
└── .dev.vars.example       # Shows which secret to set locally (OWNER_PASSWORD, SESSION_SECRET)
```
