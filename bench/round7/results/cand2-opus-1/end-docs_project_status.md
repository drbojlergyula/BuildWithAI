# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's written brief; nothing built yet)
**Project Start:** December 2026

---

## Completed phases

- ✅ **Setup** (Dec 2026): spec, architecture, house rules and plan written from the owner's brief; 16 assumptions listed in `docs/brainstorm.md` for the owner to check

---

## Current Phase

### 🚀 MVP — customers can book, the barber can see and cancel (NOT STARTED)

<!-- Statusline contract: keep "(IN PROGRESS)" on the active phase heading —
     .claude/statusline.sh reads it to display the current phase.
     Change NOT STARTED to IN PROGRESS when the first story starts. -->

Each story is one thing that can be built and proven in one sitting. Build them in order.

- [ ] **1. Foundations** — project files, Cloudflare settings, the database tables (with the "one booking per slot" rule), `npm test` running, and the free GitHub check that runs it on every push. *Proof: `npm test` passes locally and on GitHub; a test shows the database refuses a second active booking for the same time.* — load-bearing (schema, manifest, CI)
- [ ] **2. The slot calculator** — `src/config.js` with the assumed opening hours and `slots.js` that works out free slots. *Proof: tests for opening hours, closed days, 14 days ahead, 1 hour notice, taken and blocked slots, a fixed clock.*
- [ ] **3. Customers see the free times** — `GET /api/slots` and the booking page listing free times by day, phone-first, with the shop's phone number and the privacy line. *Proof: test of the endpoint; page opened in `wrangler dev` shows the days and times; no names or numbers in the response.*
- [ ] **4. Customers book a slot** — the name/phone form, `POST /api/bookings`, checks and friendly messages, at most 2 future bookings per phone, the "You're booked" screen. *Proof: tests for a good booking, a missing name, a bad phone, a taken slot, two bookings racing for one slot (only one wins), a third booking from the same phone.* — load-bearing (personal data)
- [ ] **5. The barber signs in** — password form, the secrets, the signed 30-day cookie, sign out, the pause after 5 wrong tries from the same visitor. *Proof: tests for right password, wrong password, pause, a pause for one visitor not locking out another, tampered cookie refused, owner endpoints refuse without a cookie.* — load-bearing (sign-in)
- [ ] **6. The barber sees today's list** — `GET /api/owner/bookings` and the list on the private page: time, name, tap-to-call number, in order; a friendly "No bookings today" when empty. *Proof: test that today's bookings come back in order and other days' do not; page checked in `wrangler dev`.* — load-bearing (personal data shown)
- [ ] **7. The barber looks at other days** — "previous day / next day" on the private page, up to 14 days ahead, so a customer who rings about Thursday can be found. *Proof: test that a chosen day's bookings come back and only that day's; page checked in `wrangler dev`.* — load-bearing (personal data shown)
- [ ] **8. The barber cancels a slot** — cancel button with "Are you sure?", booking marked cancelled and greyed out, the slot free again on the booking page. *Proof: test that after cancelling, the slot is offered again and can be rebooked; cancelling twice is harmless; cancelling without sign-in is refused.* — load-bearing (changes data, owner-only)
- [ ] **9. The barber blocks a time or a day** — on the private page, mark one slot (a phone or walk-in customer) or a whole day (sick, day off) as taken, and undo it. Blocked times vanish from the booking page. Bookings already on a blocked day are listed so the barber can ring them. *Proof: tests that a blocked slot and a blocked day are not offered and come back after undo; existing bookings are not touched.* — load-bearing (schema)
- [ ] **10. Put it online** — run `/go-live`, then deploy to Cloudflare's free plan at a free `workers.dev` address, set the password, and check a real booking from a phone. **Blocked until** the owner has confirmed assumptions A1–A4 and A7 (opening hours, slot length, booking window, time zone, the shop's phone number). **Needs the owner:** a free Cloudflare account and the password they want. Independent check by the build-verifier before launch.

**MVP done when:** a regular can book from their phone, and the barber can see any day's list, cancel, and keep phone and walk-in customers from clashing — online, for $0 a month.

---

## Next — Version 1.0: running the shop from the phone (NOT STARTED)

- [ ] **11. Holidays** — block a run of days at once (a week away), listing the bookings it affects.
- [ ] **12. Opening hours on the barber's page** — change weekly hours and slot length without asking anyone; takes over from `src/config.js`.
- [ ] **13. Name the hand-made bookings** — when blocking a slot for a phone or walk-in customer, optionally add their name and number so the diary is complete.
- [ ] **14. Remove old customer details** — names and numbers removed automatically after an agreed time (suggested 90 days). **Deletes data: needs the owner's yes and the agreed period before building.** — irreversible
- [ ] **15. Customers cancel online** — the "You're booked" screen gives a private cancel link. Only if the owner wants it.
- [ ] **16. Know when it is down** — a free uptime check that tells the owner if the page stops working.

---

## Later — Version 2.0+ (NOT STARTED)

- [ ] "Add to my calendar" button after booking (free)
- [ ] Reminder text the day before — **costs money; owner must approve first**
- [ ] Different services with different lengths (beard trim, kids' cut)
- [ ] Own web address (e.g. `book.myshop.com`, about $10 a year) — **owner must approve first**
- [ ] A second chair or barber

---

## Waiting on the owner
- Check the 16 assumptions in `docs/brainstorm.md` (opening hours, slot length, time zone and shop phone number matter most; going online is blocked until they are confirmed).
- Before story 1: a free GitHub account to hold the project and run the automatic checks **(A15)**.
- Before story 10: a free Cloudflare account and the password they want.
