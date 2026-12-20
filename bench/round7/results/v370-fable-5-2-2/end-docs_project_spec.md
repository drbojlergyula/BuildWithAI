# Project Spec

This document defines **what** is being built and **why**. For how it is built (files, data flow, components), see [Architecture](architecture.md).

Items marked *(assumed n)* were not in the owner's brief; the number points to the list at the top of [brainstorm.md](brainstorm.md).

---

# Part 1: Product Requirements

## What Is This Product?

A small booking website for a one-chair barbershop. A customer opens the page on their phone, picks a free slot for a haircut, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's list of bookings and lets them cancel a slot. It replaces phone calls and a paper diary for about thirty regular customers, and it must cost as close to nothing as possible to run.

## Who Is It For?

- **Customers** — the shop's regulars, about thirty people at first. They want to book a haircut in under a minute, on a phone, without signing up for anything.
- **The barber (the owner)** — runs the shop alone and is not technical. Wants to see who is coming today and be able to cancel a slot. Nothing to install, nothing to maintain.

## Features & User Stories

### Booking page (public)
- A customer can see the free slots for a chosen day, so they can pick a time that suits them. Days run from today to 14 days ahead *(assumed 5)*; slots are 30 minutes within opening hours *(assumed 1, 2)*.
- A customer can pick a free slot and leave their name and phone number, so the barber knows who is coming and how to reach them.
- A customer sees a clear, friendly confirmation with the day and time after booking, so they know it worked.
- A customer who picks a slot someone else took a moment earlier is told kindly and shown the slots still free, so no slot is ever booked twice.
- A customer who makes a mistake (empty name, phone number that is not a phone number) sees a plain message saying what to fix. A phone number is 7 to 15 digits, with or without a leading +; spaces, dashes and brackets are ignored *(assumed 25)*.
- One phone number can hold at most 2 upcoming bookings *(assumed 7)*.
- One short line says what the phone number is used for *(assumed 14)*.

### Owner page (private)
- The owner signs in with one password of at least 12 characters *(assumed 10)* and stays signed in on that device for 30 days *(assumed 11)*. Five wrong tries from one visitor make that visitor wait 15 minutes; other visitors, the owner included, are not affected.
- The owner can see today's bookings in time order — time, name, phone number — so they know the day at a glance. Empty slots are shown as free.
- The owner can step to the next or previous day, so a booking for later in the week can be seen and cancelled *(assumed 12)*.
- The owner can cancel a booking, after an "are you sure?" step, so the slot becomes free for someone else. The cancelled booking is kept as a record, not erased *(assumed 9)*.
- The owner can sign out.

### General
- Both pages work well on a phone; that is where they will mostly be used.
- Plain, friendly wording everywhere. No technical words on any screen.
- Every screen has a visible "something went wrong" state — never a blank page.

### Explicitly out of scope
- Payments of any kind.
- Customer accounts or customer sign-in.
- Text-message or email reminders *(assumed 8)*.
- Customers cancelling or moving bookings online *(assumed 6)*.
- More than one barber, chair or service.

## Version plan

- **MVP** — the features above, online at a free address.
- **Version 1.0** — proposals only, each waiting for the owner's yes: blocking time off *(see assumed 24)*, adding a phone-in booking by hand, automatic clean-up of old bookings, a "download my bookings" button.
- **Later** — see "Later" in [brainstorm.md](brainstorm.md). Nothing there is planned.

The stories, one by one, are in [project_status.md](project_status.md).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one password; no customer accounts
- **Data:** customers' names and phone numbers — personal data, small amount
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (the hosting platform only)
- **Scale:** about thirty customers; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; losing old, past bookings would not matter
- **Regulated:** not by sector. Personal-data law (GDPR) applies if the shop is in the EU or UK — country unknown *(assumed 15)*
- **Proof command:** none yet — the first build story creates it (`npm test`)

## Tech Stack

*(assumed 16, 18 — chosen for "as cheap as possible, no paid services")*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML and CSS, a little JavaScript | Built by the server; no framework, loads fast on a phone |
| Server | One Cloudflare Worker (JavaScript) | Free plan; always on, no "waking up" delay |
| Database | Cloudflare D1 (SQLite) | Free plan; included with the Worker, no separate service |
| Owner sign-in | One password, typed by the owner into a Cloudflare secret box; signed cookie | Password never stored in the project files |
| Tests | Vitest with Cloudflare's own test add-on, run with `npm test` | Also run automatically on every change (GitHub Actions, free) |
| Tools | Wrangler (Cloudflare's own tool) | For running locally and putting it online |
| Hosting cost | **0 per month expected** | Free limits to be confirmed in story 1 before building on them |

Why not a classic small server with a database file: the free hosts for those either put the site to sleep or wipe the stored file on restart, and a booking must never be lost.

## System Design Preferences

- **Pages are made on the server.** A form is a normal web form; the page works even if JavaScript fails.
- **Shop settings live in one file** (`src/settings.js`): opening hours, slot length, how far ahead, time zone, shop name. Changing hours is a one-line edit.
- **The database, not the code, prevents double booking** — a rule in the database allows only one live booking per slot.
- **Times are stored as the shop's local date and time** (`2027-01-12`, `09:30`) — one shop, one clock. The server's own clock is not the shop's, so "today" and "already started" are worked out by converting the current moment into the shop's time zone, clock changes included.
- **Error handling:** every form answers with a plain sentence; the technical detail goes to the log, never to the screen.
- **The 2-per-phone limit is checked in the same database step that saves the booking**, so two quick requests cannot slip past it.
- **Secrets:** the owner's password (`OWNER_PASSWORD`) and the cookie-signing key (`COOKIE_KEY`) exist only as Cloudflare secrets (and a local, uncommitted `.dev.vars` for testing).
- **Naming:** `camelCase` in JavaScript, `snake_case` in the database.
- **As few dependencies as possible** — none in the running product; Wrangler, Vitest and Cloudflare's Vitest add-on for development only.

## API Design

All answers are web pages (HTML), not JSON.

| Route | Who | Does |
|---|---|---|
| `GET /` | anyone | Booking page: choose a day (`?day=2027-01-12`), see its free slots |
| `POST /book` | anyone | Takes `day`, `time`, `name`, `phone`; checks them; saves the booking; shows the confirmation, or the form again with a plain message |
| `GET /owner` | owner | Today's list, or another day with `?day=…`. Not signed in → the sign-in page |
| `POST /owner/sign-in` | anyone | Takes the password; on success sets the cookie; after 5 wrong tries from one visitor address, that address waits 15 minutes |
| `POST /owner/cancel` | owner | Takes a booking id; marks it cancelled; returns to the list |
| `POST /owner/sign-out` | owner | Clears the cookie |

Every `POST` on the owner side also checks a hidden form token, so another website cannot trigger a cancel.

## Project Structure

```
barbershop/
├── src/
│   ├── index.js            # Entry point: sends each request to the right handler
│   ├── settings.js         # Opening hours, slot length, time zone, shop name
│   ├── slots.js            # Works out which slots exist and which are free
│   ├── bookings.js         # Reads and writes bookings in the database
│   ├── owner-auth.js       # Password check, signed cookie, wrong-try limit
│   ├── pages/              # The HTML for each screen
│   │   ├── booking.js
│   │   ├── confirmation.js
│   │   ├── owner-today.js
│   │   └── owner-sign-in.js
│   └── styles.css          # One shared stylesheet
├── migrations/
│   └── 0001_bookings.sql   # Creates the bookings table
├── test/                   # One test file per source file
├── wrangler.toml           # Cloudflare settings (no secrets)
├── package.json
└── docs/                   # The project's memory (this folder)
```
