# Project Spec

This document defines **what** is being built and **why**. It covers product requirements and engineering decisions.
For how it is built (files, data flow, components), see [Architecture](architecture.md).

> Set up on 2026-12-20 from the owner's written brief, without an interview. Everything the brief did not say is a numbered assumption in [brainstorm.md](brainstorm.md) — look for "(A#)" markers below.

---

# Part 1: Product Requirements

## What Is This Product?

A small booking page for a one-chair barbershop. A customer opens the page on their phone, sees the free haircut slots, picks one and leaves their name and phone number — no account, no payment. The barber has a private page, behind one password, that shows today's bookings and lets him cancel a slot, which makes it free again. It replaces phone calls and memory for a small group of regulars (about thirty people at first), and it should cost nothing, or close to nothing, to run.

## Who Is It For?

- **Customers (regulars)** — about thirty people the barber already knows. They want to book a haircut in under a minute from their phone without calling. They never sign in.
- **The barber (owner)** — runs the shop alone, is not technical. Wants to glance at today's list between cuts and cancel a slot when plans change.

## Features & User Stories

### Booking (public page)
- A customer can see the free haircut slots for the coming days (A3: next 14 days), grouped by day, so they can pick a time that suits them.
- A customer can pick a free slot and leave their name and phone number, so the barber knows who is coming and how to reach them.
- A customer sees a clear, friendly confirmation ("You're booked for Tuesday 24 December at 10:30. See you then!") that also shows the shop's phone number for changes and suggests taking a screenshot, so they know it worked and can find it again.
- A customer who picks a slot someone else just took gets a friendly message and the up-to-date list, so the same slot is never given to two people.
- A customer who leaves the name or phone empty, or types something that is clearly not a phone number, is told what to fix in plain words.
- Slots in the past, and slots starting within the next hour (A5), are not offered.
- If anything unexpected goes wrong, the customer sees "Sorry, something went wrong. Please phone the shop on …" — never a blank page or an error code.

### The barber's page (private)
- The barber can open his page with one password, so customers' names and phone numbers stay private.
- The barber can see today's bookings in time order — time, name, phone number (tap to call) — so he knows who is next.
- The barber can look at any coming day in the booking window, not only today, so he can phone people if he has to close.
- The barber can cancel a booked slot (after an "Are you sure?" step), so the slot becomes free again for others to book.
- The barber can close a whole day (ill, holiday), so customers can no longer book it; existing bookings that day stay on his list for him to phone and cancel.
- The barber can sign out, and his page signs itself out after a while (A10), so a borrowed phone does not stay signed in.

### General
- Works well on a phone first; also fine on a computer.
- Plain, friendly wording everywhere — no technical words, no error codes.
- One haircut type, one length (A2: 30 minutes), one chair: a slot is either free or booked.

### Not in scope (for now)
- Payments of any kind.
- Customer accounts or customer sign-in.
- Text or email messages (confirmations, reminders) — these usually cost money; ask the owner first (v2.0+).
- Customers cancelling or moving their own booking — they phone the shop (A8).
- Several services, several barbers or chairs.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (link shared with regulars); private owner page
- **Sign-in:** the owner only, one password; no customer accounts
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none beyond the free hosting platform (Cloudflare)
- **Scale:** about thirty regular customers, a handful of bookings a day
- **Loss tolerance:** a booking must never be lost, and a slot must never be given to two people; clearing old, past bookings is proposed but pending the owner's yes
- **Regulated:** no special regime; EU privacy law (GDPR) likely applies to names and phone numbers — country to confirm (A12)
- **Proof command:** none yet — the first story creates it (`npm test`, A15)

## Tech Stack

Chosen for running cost: everything fits a free tier, nothing needs a server to look after.

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS, a little JavaScript | No framework — two small pages don't need one |
| Server logic | Cloudflare Worker (JavaScript) | Free tier is far beyond our traffic; no server to maintain |
| Database | Cloudflare D1 (SQLite) | Free tier; a real database, so bookings survive restarts |
| Owner sign-in | One password stored as a secret on Cloudflare; signed, time-limited cookie | No user accounts needed |
| Tests | Vitest with Cloudflare's Workers test pool | Runs the real Worker and database locally |
| Local running | `wrangler dev` | Same tool deploys it later |
| Hosting | Cloudflare free plan, `*.workers.dev` address | $0/month; a custom web address is optional and would cost ~$10/year — ask first |

Free-tier limits are an assumption to re-check at go-live (A14).

## System Design Preferences

- **API style:** a few small JSON endpoints; pages are static files.
- **File structure:** layer-based — `public/` for pages, `src/` for the Worker, `migrations/` for the database, `test/` for tests.
- **Naming:** kebab-case files, camelCase JavaScript.
- **Times:** stored as local shop date + time strings (`2026-12-24`, `10:30`) in the shop's time zone (A4); never let the visitor's phone clock decide what "today" is.
- **Double booking** is prevented by the database itself (unique active booking per slot), not only by a check in code.
- **Cancel = mark cancelled**, never delete, so a mistaken cancel can be seen.
- **All wording** lives in the pages, in plain English (A1).

## API Design

### GET /api/slots
Free slots for the booking window.
```json
{ "days": [ { "date": "2026-12-24", "label": "Tuesday 24 December", "times": ["09:00", "09:30"] } ] }
```

### POST /api/bookings
```json
{ "date": "2026-12-24", "time": "10:30", "name": "string", "phone": "string" }
```
Success: `{ "ok": true, "message": "You're booked for Tuesday 24 December at 10:30. See you then!" }`
Errors: `{ "ok": false, "error": "SLOT_TAKEN | INVALID | NOT_OFFERED | SERVER_ERROR", "message": "plain-English text" }`

### POST /api/owner/login · POST /api/owner/logout
Login body `{ "password": "string" }`; sets / clears the signed session cookie.

### GET /api/owner/day?date=YYYY-MM-DD *(signed in; defaults to today)*
`{ "date": "2026-12-20", "closed": false, "bookings": [ { "id": 1, "time": "10:30", "name": "…", "phone": "…" } ] }`

### POST /api/owner/days/:date/close · POST /api/owner/days/:date/open *(signed in)*
Closes a day to new bookings, or opens it again.

### POST /api/owner/bookings/:id/cancel *(signed in)*
Marks the booking cancelled; the slot becomes free again.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Booking page (customers)
│   ├── owner.html          # The barber's page (password)
│   └── styles.css
├── src/
│   ├── index.js            # Worker entry: routes requests
│   ├── slots.js            # Opening hours → list of slots
│   ├── bookings.js         # Book, list, cancel
│   ├── auth.js             # Password check, session cookie
│   └── config.js           # Opening hours, slot length, time zone, booking window
├── migrations/
│   └── 0001_bookings.sql   # bookings and closed_days tables
├── test/                   # Vitest tests (the proof command)
├── wrangler.toml           # Cloudflare settings (no secrets in it)
├── package.json
└── .dev.vars.example       # Local password example — real values never committed
```
