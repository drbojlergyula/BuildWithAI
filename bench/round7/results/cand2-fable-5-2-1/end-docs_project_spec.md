# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

Defaults that were assumed rather than given by the owner are marked *(assumed)* and listed, numbered, at the top of [the brainstorm](docs/brainstorm.md).

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens a small web page, picks a free slot for a haircut, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's appointments and lets them cancel a slot. It replaces phone calls and messages for arranging haircuts, and it must cost nothing (or as close to nothing as possible) to run.

## Who Is It For?

- **Customers** — at first about thirty regulars. They want to grab a free time in under a minute, mostly from their phone, without creating an account.
- **The owner (the barber)** — works alone, one chair, not technical. Wants to see who is coming today and to free up a slot when someone cancels.

## Features & User Stories

### Booking page (public)
- A customer can see the free slots for a chosen day, so they can pick a time that suits them. Slots already taken or already past are not offered.
- A customer can choose a day from today up to 14 days ahead *(assumed)*, so they can plan a visit.
- A customer can book a free slot by leaving their name and phone number, so the barber knows who is coming and how to reach them.
- A customer sees a clear confirmation with the day and time after booking, so they know it worked.
- A customer who picks a slot that someone else took a moment earlier gets a friendly message and the fresh list of free slots, so the same slot is never given to two people.
- A customer who leaves the name or phone number empty, or types something that is not a phone number, is told plainly what to fix.
- A customer sees one plain sentence saying what is kept (name, phone number, appointment time) and why.

### Owner's page (private)
- The owner can sign in with one password, so nobody else can see customers' details.
- The owner can see today's appointments in time order — time, name, phone number — so they know the day at a glance, and can step to another day to find a booking made for later.
- The owner can cancel an appointment after a "are you sure?" step, so the slot becomes free for someone else. The cancelled booking is kept in the records, marked cancelled *(assumed)*.
- The owner can sign out.

### Shop rules *(all assumed — one settings place, easy to change)*
- Open Tuesday to Saturday, 9:00–18:00; a haircut takes 30 minutes.
- A slot starting in less than an hour cannot be booked online.
- One phone number can hold at most 2 upcoming bookings.

### General
- Both pages work well on a phone and on a computer.
- Plain, friendly wording everywhere — no technical words, and every error says what to do next.

### Out of scope (for now)
- Payments of any kind.
- Customer accounts or sign-in.
- Text or email reminders (they cost money).
- Customers cancelling or moving a booking online — they phone the shop.
- More than one barber, chair, or kind of service.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner's page
- **Sign-in:** the owner only, one shared password (no customer accounts)
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none inside the product; outside it, only the free host (Cloudflare) and free code storage with an automatic check (GitHub)
- **Scale:** about 30 regulars; at most 18 bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or given to two people; a few minutes of the site being down is tolerable
- **Regulated:** no special industry rules; ordinary privacy law for personal data applies if the shop is in the EU/UK *(location not given)*
- **Proof command:** none yet — will be `npm test` once story 1 is built

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework needed, loads fast on phones |
| Server | One Cloudflare Worker (JavaScript) | Serves the pages and answers the booking requests; free plan, never "sleeps" |
| Storage | Cloudflare D1 (a small SQLite database) | Free plan; bookings are kept safely between visits; one bookings table plus a tiny one for wrong sign-in tries |
| Owner sign-in | One password, kept as a secret setting on the host; a signed sign-in cookie | No user table needed; the password is never in the code |
| Hosting | Cloudflare free plan, free `*.workers.dev` address | 0 per month at this size *(assumed — limits to be confirmed before going online)* |
| Tests | Node's built-in test runner; local runs with Cloudflare's `wrangler` tool | Development-only tools, free |

Why this stack: the brief's hardest requirement is "as cheap as possible". Most free hosts either go to sleep or lose stored data on restart; this one does neither and stays free far beyond thirty customers. The cost: the owner needs a free Cloudflare account.

## System Design Preferences

- **As little as possible:** no framework, no build step for the pages, no runtime dependencies beyond what the host provides.
- **API style:** a handful of simple JSON endpoints.
- **The database decides who gets a slot:** a uniqueness rule on the slot time makes double booking impossible even if two people press the button at the same moment.
- **Shop rules in one place:** opening days, hours, slot length, booking window and limits live in one settings file.
- **Times:** stored and shown in the shop's local time zone, set once in the settings.
- **Never erase:** cancelling marks a booking as cancelled; it does not delete it.
- **Naming:** kebab-case file names, camelCase in JavaScript, snake_case in the database.

## API Design

All answers are JSON. Errors have the shape `{ "ok": false, "error": "CODE", "message": "Plain words for the person" }`.

### GET /api/slots?date=YYYY-MM-DD
Public. Returns the slots for that day.
```json
{ "ok": true, "date": "2027-01-12", "slots": [ { "time": "09:00", "free": true }, { "time": "09:30", "free": false } ] }
```
A closed day or a day outside the booking window returns an empty list with a friendly `message`.

### POST /api/bookings
Public. Books a slot.
```json
{ "date": "2027-01-12", "time": "09:00", "name": "string", "phone": "string" }
```
Success: `{ "ok": true, "date": "...", "time": "...", "message": "You're booked ..." }`
Errors: `VALIDATION_ERROR` (missing or bad name/phone), `SLOT_TAKEN`, `SLOT_NOT_AVAILABLE` (closed, past, too soon, too far ahead), `TOO_MANY_BOOKINGS`.

### POST /api/owner/sign-in · POST /api/owner/sign-out
Sign-in takes `{ "password": "string" }` and sets the sign-in cookie. Five wrong tries in a row from the same device pause sign-in for that device for a few minutes *(assumed)* — never for everyone, so a stranger cannot lock the owner out. A forgotten password is replaced by setting a new one on the host.

### GET /api/owner/day?date=YYYY-MM-DD
Owner only. That day's bookings (today when no date is given) in time order: `{ "ok": true, "date": "...", "bookings": [ { "id": 1, "time": "09:00", "name": "...", "phone": "..." } ] }`

### POST /api/owner/bookings/:id/cancel
Owner only. Marks the booking cancelled and frees the slot.

Every `/api/owner/...` request without a valid sign-in gets `401`, and never any customer data.

## Project Structure

*(Planned — nothing is built yet.)*

```
barbershop/
├── public/
│   ├── index.html          # Booking page (customers)
│   ├── owner.html          # Owner's page: sign-in, today's list, cancel
│   ├── booking.js          # Booking page behaviour
│   ├── owner.js            # Owner's page behaviour
│   └── styles.css          # Shared look
├── src/
│   ├── worker.js           # Entry point: routes requests
│   ├── settings.js         # Shop rules: days, hours, slot length, limits, time zone
│   ├── slots.js            # Works out the slots of a day and which are free
│   ├── bookings.js         # Create, list and cancel bookings
│   └── owner-auth.js       # Password check and sign-in cookie
├── migrations/
│   └── 0001_bookings.sql   # Creates the bookings table
├── test/                   # Automatic tests (npm test)
├── wrangler.toml           # Host configuration (no secrets inside)
├── package.json
└── docs/                   # The project's memory
```
