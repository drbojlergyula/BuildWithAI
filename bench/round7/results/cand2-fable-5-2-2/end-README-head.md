# Barbershop booking page

A small web page where a customer picks a free slot for a haircut and leaves a name and a phone number, and a private page where the barber sees today's bookings and can cancel one.

- No payments. No customer accounts. The owner's page is behind one password.
- Built to cost nothing to run: plain pages, one small Cloudflare Worker and one small database, all on Cloudflare's free plan.

**Status: set up, not built yet.** The documents and the plan exist; the code does not. The plan is in [docs/project_status.md](docs/project_status.md).

## Where things are

| To find out… | Read |
|---|---|
| What is being built, and for whom | [docs/project_spec.md](docs/project_spec.md) |
| How it will be built | [docs/architecture.md](docs/architecture.md) |
| The rules everything must follow | [docs/house_rules.md](docs/house_rules.md) |
| What is done and what is next | [docs/project_status.md](docs/project_status.md) |
| Why something was decided | [docs/decisions.md](docs/decisions.md) |
| What was assumed and still needs the owner's yes | [docs/brainstorm.md](docs/brainstorm.md) |

## How to start it

*Not built yet.* Once the first story is built, it will be:

```
npm install
npm run dev
```

and the booking page will open at the local address the command prints.

## How to check it works

*Not built yet.* Once the first story is built, `npm test` will run the automatic checks.

## Working on it

Open this folder in an AI coding assistant and say "build the next thing" (or type `/build-next` in Claude Code). It builds the next story in the plan, runs it, and records what it did.

## Putting it online