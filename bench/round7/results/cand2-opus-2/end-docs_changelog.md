# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project set up

### Added
- Project documents filled in from the owner's written brief (no interview — the owner was away): a booking page for a one-chair barbershop, where regulars pick a free haircut slot and leave a name and phone number, and a password-protected owner page with today's list and cancelling.
- Decided: Cloudflare Workers + D1 on the free plan, plain HTML/JS, one owner password as a secret; MVP of nine stories, then v1.0 and v2.0+.
- First advisor review: MVP widened to upcoming days, blocking time off, a per-phone limit, minimum notice and a privacy note; recovery steps added to the architecture.
- 17 numbered assumptions for the owner to review, at the top of `docs/brainstorm.md`. Nothing built yet.
