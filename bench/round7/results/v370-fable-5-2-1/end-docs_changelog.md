# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project set up

### Added
- The project's documents, written from the owner's brief for a one-chair barbershop booking page: what is being built (`project_spec.md`), how (`architecture.md`), the owner's rules (`house_rules.md`), the plan in 14 small stories (`project_status.md`) and the decisions made (`decisions.md`).
- 22 numbered assumptions in `brainstorm.md` — everything the brief did not say, for the owner to review.

### Decided
- Free hosting on Cloudflare (pages, program and database together), no paid services, no framework.
- MVP = customers book a slot; the owner signs in, sees today and can cancel. Everything else is later.

### Removed
- The starter template's own example content and history from the project documents.

### Changed
- The same day, the advisor's first review reshaped the plan: automatic tests moved to story 2, two large stories split, an early visit to the real address added, the restore drill moved into go-live, the wrong-password pause made per visitor, and cancelling now asks whether to free the slot or keep it closed.

### Not done
- Nothing is built. No code, no hosting account, no cost.
