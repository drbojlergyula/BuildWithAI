# Changelog

All notable changes to this project are recorded here, newest first.

---

## 2026-12-13 — Project set up

### Added
- The project's documents, written from the owner's brief: what is being built (`project_spec.md`), how (`architecture.md`), the owner's rules (`house_rules.md`), the plan (`project_status.md`) and the first decisions (`decisions.md`).
- A numbered list of 19 assumptions at the top of `brainstorm.md` — everything the brief did not say, for the owner to review.

### Decided
- A one-chair barbershop booking site: public booking page (slot, name, phone), private owner page (today's list, cancel) behind one password. No payments, no customer sign-in.
- To run for free: one Cloudflare Worker with a D1 database on the free plan, plain server-made pages.
- The MVP is nine small stories; nothing is built yet.

### Removed
- The template's example content and its own history from the project documents.
