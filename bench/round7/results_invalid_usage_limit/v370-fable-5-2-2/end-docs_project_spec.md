# Project Spec

This document defines **what** is being built and **why**.
For how it is built (files, data flow, components), see [Architecture](architecture.md).

> Set up on 2026-12-13 from the owner's written brief, without an interview. Everything the brief did not say is a numbered assumption (A1, A2, …) listed at the top of [brainstorm.md](brainstorm.md). Where this spec leans on one, it says so.

---

# Part 1: Product Requirements

## What Is This Product?

A small booking website for a one-chair barbershop. A customer opens the page, picks a free time for a haircut, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's bookings and lets them cancel one. It replaces taking bookings by phone or message, and it has to cost as close to nothing as possible to run.

## Who Is It For?

- **Customers** — at first the shop's regulars, about thirty people. They want to grab a slot in under a minute from their phone, without signing up for anything.
- **The barber (owner)** — runs the shop alone and is not technical. Wants to glance at today's list and cancel a slot when needed.

## Features & User Stories

### Booking page (public)
- A customer can see which times are free over the coming days, so they can choose one that suits them. *(Opening hours, slot length and how far ahead: A1–A3.)*
- A customer can pick a free slot, type their name and phone number and confirm, so the slot is theirs without calling the shop.
- A customer sees a clear, friendly confirmation with the day and time, so they know the booking went through.
- A slot that is taken is no longer offered, and two people can never end up with the same slot — if two try at the same moment, the second sees a friendly "that one has just gone, please pick another".
- A customer who makes a mistake (empty name, a phone number that is not a phone number) is told plainly what to fix.
- A customer can see the shop's phone number on the page, so they know how to change or cancel a booking. *(Customers cannot cancel online in the first version: A5.)*

### Owner page (private)
- The owner can sign in with one password, so nobody else sees customers' names and numbers.
- The owner stays signed in on their own phone or computer for a while, so they do not type the password every morning. *(30 days: A9.)*
- The owner can see today's bookings in time order — time, name, phone number — so they know who is coming.
- The owner can cancel a booking, after a "are you sure?" step, so the slot becomes free again on the public page. *(The owner lets the customer know themselves, by phone: A6.)*
- The owner can sign out.

### General
- Works well on a phone first, and on a computer.
- Plain, friendly wording everywhere. No jargon, no error codes shown to people.
- Every form shows a clear message when something goes wrong.
- Light protection against junk bookings, with nothing for the customer to solve. *(A12.)*

### Not in this product (for now)
- No payments, deposits or prices.
- No customer accounts or sign-in.
- No text-message or email reminders (they cost money or need an outside service).
- No choice of services or staff — one chair, one kind of appointment.
- No online cancelling or rescheduling by customers.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one shared password; no customer accounts
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (the hosting provider only)
- **Scale:** about thirty regulars; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must not be lost or double-booked; losing old, past bookings does not matter
- **Regulated:** no special rules for the trade; ordinary privacy law for names and phone numbers applies, depending on the country (A13)
- **Proof command:** none yet — the first build story creates it (planned: `npm test`) and adds a free automatic check that runs it on every save to GitHub

## Tech Stack

Chosen for one reason above all: **it runs for free** at this size, and stays awake (no "sleeping" server that makes the first customer of the day wait). See A14 — the free limits must be re-confirmed before the first build.

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML and CSS, made on the server | Ordinary forms; works without JavaScript in the browser; no framework |
| Server | One Cloudflare Worker (JavaScript) | A small program the host runs on demand; free plan |
| Database | Cloudflare D1 (SQLite) | Free plan; one small table; the database itself refuses double bookings |
| Owner sign-in | One password kept in the host's secret store; a signed cookie keeps the owner signed in | No user table; password never in the code |
| Hosting | Cloudflare free plan, at the free `…workers.dev` address | $0/month. A custom web address costs money → ask first (A10) |
| Tests | Vitest with Cloudflare's local test setup | Runs on the developer machine and in CI; nothing paid |

Dependencies are kept to the build tools only (`wrangler`, `vitest` and Cloudflare's test helper). No runtime libraries.

## System Design Preferences

- **Style:** server-made pages and plain form posts. No single-page app, no separate API.
- **Settings in one place:** shop name, shop phone number, opening hours, slot length, booking window and time zone live in one small settings file, so changing them is a one-line job.
- **Time:** all slot times are the shop's local time; one fixed time zone setting.
- **Cancelling keeps a record:** a cancelled booking is marked cancelled, not erased.
- **Naming:** kebab-case file names, camelCase in JavaScript, snake_case in the database.
- **Wording:** every text a person sees is plain and friendly; technical detail goes to the logs, never the page.

## API Design

Pages and form posts, not a JSON API.

| Route | Who | What it does |
|---|---|---|
| `GET /` | anyone | Booking page: the coming days and their free slots |
| `POST /book` | anyone | Takes slot, name, phone. Saves the booking and shows the confirmation — or the form again with a plain message (missing field, slot just taken, too many bookings for this number) |
| `GET /owner/login` | anyone | Password form |
| `POST /owner/login` | anyone | Checks the password, slows down repeated wrong tries, sets the sign-in cookie |
| `GET /owner` | owner | Today's bookings in time order; sends to the login page if not signed in |
| `POST /owner/cancel` | owner | Cancels one booking (after the confirm step) and frees the slot |
| `POST /owner/logout` | owner | Signs out |

## Project Structure

Planned layout (nothing is built yet):

```
barbershop/
├── src/
│   ├── index.js          # entry point: sends each request to the right page
│   ├── settings.js       # shop name, phone, opening hours, slot length, time zone
│   ├── slots.js          # works out the slots for a day and which are free
│   ├── bookings.js       # reads and writes bookings in the database
│   ├── owner-auth.js     # password check, sign-in cookie, wrong-try limit
│   └── pages.js          # the HTML for each page, and the shared styles
├── migrations/
│   └── 0001_bookings.sql # creates the bookings table
├── test/                 # automatic tests (the proof command runs these)
├── wrangler.toml         # hosting configuration (no secrets in it)
├── .dev.vars.example     # names of the secrets needed, without their values
├── package.json
└── docs/                 # the project's memory
```
