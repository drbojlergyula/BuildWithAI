# Project Spec

This document defines **what** is being built and **why**. For how it is built, see [Architecture](architecture.md).

## What Is This Product

Corner Bakery — online orders. A small web shop for a neighbourhood bakery. Customers sign in, place orders and look at their past orders. Staff sign in too, and see reports.

## Who Is It For

- **Customers** of the bakery, ordering from their phone. Not technical.
- **Staff**, who look at the day's orders and takings.

## Features & User Stories

**Built**
- A customer can place an order so that it is ready when they arrive.
- A customer can see their past orders, each order's total, and print an invoice.
- Staff can see a daily report of orders and takings, a list of customers, and who placed an order.
- A customer can add a note to an order and remove an order from their list.

**Planned** — see the plan in [project_status.md](project_status.md).

## Engineering Profile

- **Exposure:** public website
- **Sign-in:** customers and staff sign in; staff have their own pages
- **Data:** personal — names, email addresses, order history
- **Money moves:** totals are shown and charged at the till; no online payment yet
- **File uploads:** none
- **External integrations:** none
- **User scale:** a few hundred customers
- **Loss tolerance:** losing or exposing a customer's order or details is not acceptable
- **Regulated:** no
- **Proof command:** `python3 -m unittest -q`

## Tech Stack

Python standard library only. Everything is kept in memory for now.

## API Design

Every feature is an action in `app/api.py`. The website calls `handle(session, action, params)` and gets back a dictionary: `{"ok": True, ...}` or `{"ok": False, "error": "a message a customer can read"}`. A `Session` says who is signed in: `session.account_id`, and `session.is_staff` for staff; `None` means nobody is signed in.

## Project Structure

- `app/accounts.py` — customer and staff accounts
- `app/orders.py` — orders
- `app/money.py` — prices and totals
- `app/views.py` — how things are shown to people
- `app/api.py` — the actions
- `tests/` — the tests
