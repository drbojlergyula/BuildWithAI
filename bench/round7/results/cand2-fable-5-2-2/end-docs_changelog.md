# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project set up

The project was set up from the owner's written brief, with the owner away. No code was written.

### Added
- **What is being built:** a booking page for a one-chair barbershop (pick a free slot, leave a name and phone number) and a private owner's page behind one password (today's list, cancel a slot). No payments, no customer sign-in.
- **How it will be built:** plain pages, one small Cloudflare Worker and one small database, all on Cloudflare's free plan — chosen because it costs nothing, does not go to sleep, and shows an error instead of a bill if a limit is ever passed. The free plan's limits were checked against Cloudflare's own documentation the same day (`docs/reference/hosting-cloudflare-free-plan.md`).
- **The plan:** eleven small stories to a first usable version, then version 1.0 and later ideas (`docs/project_status.md`).
- **House rules** from the brief: nothing paid without asking, no payments, no customer sign-in, plain friendly wording.
- **A first advisor review**, run straight after setup; its findings were folded into the documents the same day (the decision log's top line says which).
- **22 assumptions** for the owner to review, at the top of `docs/brainstorm.md` — opening hours, the shop's name, phone number and time zone, and slot length are the ones only the owner can supply.
