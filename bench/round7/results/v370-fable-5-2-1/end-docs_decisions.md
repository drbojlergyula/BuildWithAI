# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why.
     Maintained AUTOMATICALLY by the AI workflows (/start, /new-feature, /build-next,
     /update-docs-and-commit, /fix-bug) whenever a decision is made — you never have
     to remember to update this file. This is the project's answer to
     "wait, why did we do it that way?" -->

- 2026-12-20 — After the first advisor review the plan changed: the hosting check moved to story 1; seeing other days and closing time off moved into the first version; the privacy note moved to the booking page from day one; the 90-day clean-up now waits for the owner's yes. Why: customers book 14 days ahead and cannot cancel themselves, so an owner who sees only today could not manage the diary; and a house rule forbids erasing in bulk without asking. This supersedes the cut line below where they differ.
- 2026-12-20 — ASSUMPTION — review me — setup ran without an interview; 21 numbered assumptions (A1–A21) stand in for the owner's answers, listed at the top of `docs/brainstorm.md`. The ones only the owner knows: opening hours (A1), slot length (A2), shop name (A4), time zone and country (A8). Why: the owner was away and said to take sensible defaults and write them down.
- 2026-12-20 — No new skills or agents created at setup; two candidates noted in the brainstorm (A19). Why: only the owner's own word creates one.
- 2026-12-20 — First version stops at: book a slot, owner sign-in, today's list, cancel, go online. Other days, time off, privacy clean-up, safety copy and automatic test runs wait for v1.0; reminders, self-cancel, services and a custom address wait for v2.0+. Why: the smallest thing that replaces the phone call for thirty regulars.
- 2026-12-20 — No reminders or messages of any kind; the owner phones a customer after cancelling. Why: every reliable way to send messages costs money or needs an outside service, and the owner said no paid services without asking.
- 2026-12-20 — Cancelling marks a booking cancelled instead of erasing it, and the slot is offered again at once. Why: nothing is lost by a slip of the finger, and a record remains.
- 2026-12-20 — Double booking is prevented by a rule in the database, not only by the page. Why: "a slot is never booked twice" is the one promise this product cannot break.
- 2026-12-20 — Times are stored as the shop's local date and time, never converted between time zones. Why: one shop, one place; conversion is where booking systems go wrong.
- 2026-12-20 — Owner sign-in is one password kept as a hosting secret plus a signed cookie; no accounts, no outside sign-in service. Why: the brief asks for exactly one password, and it adds no cost or dependency.
- 2026-12-20 — Stack: plain HTML/CSS/JavaScript pages, Cloudflare Workers for the server, Cloudflare D1 for the bookings, the free `workers.dev` address. Why: $0 a month, always awake, and the data stays put — free hosts that put a small app to sleep or wipe its disk would lose bookings. The free allowances are from general knowledge, not looked up; story 1 of the plan confirms them before anything is built.
- 2026-12-20 — Project set up from the owner's written brief using interview-free setup. Why: the owner handed over the whole brief and was away.
