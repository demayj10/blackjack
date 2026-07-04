# Blackjack Systems Design Roadmap

A project for learning systems design incrementally by evolving a simple blackjack game
from a local CLI app into a full client/server, real-time, multiplayer system.

**Suggested stack:** Python (FastAPI) for the backend, JavaScript/TypeScript for the frontend.

---

## Phase 1 — CLI + Local Persistence

**Goal:** Get a working game loop and learn basic state persistence.

- Implement core blackjack rules in a CLI app (deal, hit, stand, dealer logic, payouts).
- Save player profile + pot to a local JSON file on exit; load it on startup.
- Player is recognized across sessions ("welcome back").

**Concepts learned:** serialization, basic state persistence.

---

## Phase 2 — Real Database + Stats

**Goal:** Move from a flat file to a proper relational schema and track history.

- Replace JSON file with SQLite.
- Design schema: `players`, `games`, `hands`, `bets`.
- Track win/loss/push rate, streaks, biggest win, lifetime stats.
- Wrap bet placement + payout logic in a database transaction.
- Deliberately kill the process mid-update to observe what breaks without transactions.

**Concepts learned:** relational schema design, transactions, atomicity.

---

## Phase 3 — Split into Client + API

**Goal:** Separate game logic from the interface via a network boundary.

- Expose game actions (deal, hit, stand, bet) via a REST API (FastAPI/Flask/Express).
- Turn the CLI into a thin client that calls the API over HTTP.
- Add simple token-based auth so profiles are tied to a login, not a machine.
- Build a static browser UI (plain HTML/JS) that also calls the same API.

**Concepts learned:** client/server architecture, REST API design, auth basics.

---

## Phase 4 — Server-Authoritative State

**Goal:** Make the server the single source of truth.

- Move all game logic and RNG server-side.
- Client only sends actions; server computes and returns resulting state.
- Prevent clients from being able to fake outcomes (e.g. "I won, pay me").

**Concepts learned:** trust boundaries, authoritative server design.

---

## Phase 5 — Concurrency

**Goal:** Handle multiple players hitting shared state at once.

- Support multiple players against a shared table or leaderboard.
- Reproduce race conditions (two simultaneous bets on the same pot).
- Apply row-level locking, optimistic concurrency (version numbers), or a write queue.

**Concepts learned:** concurrency control, race conditions, locking strategies.

---

## Phase 6 — Real-Time Multiplayer (WebSockets)

**Goal:** Push live state to the browser instead of polling.

- Add WebSockets so all players at a table see cards/pot update live.
- Design a message protocol (event types, ordering guarantees).
- Handle reconnect logic after a dropped connection mid-hand.

**Concepts learned:** real-time protocols, state broadcasting, reconnect handling.

---

## Phase 7 — Caching & Async Work

**Goal:** Separate "must happen now" from "can happen eventually."

- Add Redis for a live leaderboard (sorted sets work well here).
- Offload heavy work (e.g. recomputing lifetime stats) to a background job queue
  (Celery, BullMQ, etc.) instead of doing it synchronously in the request path.

**Concepts learned:** caching, background job processing, async architecture.

---

## Phase 8 — Observability

**Goal:** Make the system debuggable and operable, not just functional.

- Add structured logging.
- Track metrics: games/sec, average bet size, error rates.
- Add basic tracing across API → DB → cache calls.
- Add a health-check endpoint.

**Concepts learned:** logging, metrics, tracing, operability.

---

## Phase 9 — Testing & Deployment

**Goal:** Treat the project like something that could actually run in production.

- Unit tests for game logic edge cases (splits, double-down, soft-17, insurance).
- Integration tests against a test database.
- Containerize with Docker; set up CI/CD.
- Load-test the API (locust/k6) to find breaking points.

**Concepts learned:** testing strategy, containerization, CI/CD, load testing.

---

## Phase 10 — Event Sourcing (Capstone)

**Goal:** Rethink state as a derived result of an event log.

- Store an append-only log of events (`bet_placed`, `card_dealt`, `hand_resolved`).
- Derive current state (pot, stats) by replaying events rather than storing it directly.
- Use this for full auditability — "why is this player's balance wrong?" becomes debuggable.

**Concepts learned:** event sourcing, audit trails, derived state.

---

## Frontend Track (runs alongside Phases 3–9)

| Stage | Focus | Pairs With |
|---|---|---|
| A | Static UI (HTML/JS) hitting the REST API | Phase 3 |
| B | Client-side state management + optimistic UI updates | Phase 3–4 |
| C | WebSockets for a live table | Phase 6 |
| D | Multi-tab / multi-device session consistency | Phase 6–7 |
| E | Deployment: CORS, reverse proxy, auth token storage (cookies vs localStorage) | Phase 9 |
| Stretch | Server-side rendering or PWA with offline/resync handling | Optional |

---

## General Principles Throughout

- Treat the pot/money handling with the same care a real fintech system would:
  atomicity, idempotent APIs (no double-charging on retry), audit logs.
- Avoid premature distribution — a clean monolith teaches more per hour than
  early microservices or Kubernetes.
- Each phase should be motivated by a real limitation of the previous one, not
  added just because it's a buzzword.