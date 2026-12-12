# DARA roadmap

A roadmap item is not implemented merely because it appears here.

## Foundation — 0.8.0

- [x] Component manifests and validation.
- [x] Persistent GAAP Registry / Capability Index.
- [x] Public catalogue query/export and local JSON Lines transport.
- [x] Deterministic IPOS analysis and plan construction for supported request patterns.
- [x] Initial persistent Working Manager and dependency-wave schedule.
- [x] File-integrity AAVP.
- [x] Result-contract AAVP.

## DES — DARA Event System

### DES 0.1.0 — foundation added

- [x] Versioned event envelope (`DARA_EVENT_1.0`).
- [x] Append-only JSONL journal, one file per Working.
- [x] Monotonic sequence numbers and unique event IDs.
- [x] Bounded JSON payloads and validation of Working IDs / event types.
- [x] Local subscriptions with optional event-type filtering.
- [x] Callback failure reporting without losing the persisted event.
- [x] Tests for persistence, ordering, duplicates, malformed input, subscriptions, and thread concurrency.

### Remaining DES work

- [ ] Define the canonical event catalogue and payload schemas for task lifecycle events.
- [ ] Add durable consumer checkpoints and replay/consumer recovery.
- [ ] Add multi-process writer coordination or a single-writer service contract.
- [ ] Add idempotent consumer processing and dead-letter/error policy.
- [ ] Design a transactional outbox linking Working state changes to event persistence.
- [ ] Integrate DES with Working Manager only after crash-consistency tests pass.
- [ ] Define and enforce legal Working/task state transitions from accepted events.

## Next architecture layers

### DPG — DARA Permission Gate

- Resolve requested capabilities against trusted registry entries.
- Check permission scope, policy, user authorization, and confirmation requirements.
- Fail closed when authorization is missing or ambiguous.

### DEM — DARA Execution Manager

- Dispatch only tasks that are ready, authorized, and bound to trusted implementations.
- Support bounded sequential and parallel work.
- Capture outputs, errors, timeouts, cancellation, and uncertain outcomes.
- Update Working state through accepted DES events.

### External protocol and future integration

- Formalize request submission, discovery, clarification, status, cancellation, and result retrieval.
- Add an AutoBridge adapter only after explicit approval and without changing its engine.

## Development rule

Complete and test each increment before building the next dependent layer. Distinguish proposed, designed, implemented, automated-tested, and manually verified on Windows.
