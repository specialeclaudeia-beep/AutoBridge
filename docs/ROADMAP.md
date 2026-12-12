# DARA roadmap

This roadmap records the proposed order of development. An item is not implemented merely because it appears here.

## Current foundation — 0.8.0

- [x] Component manifests and validation.
- [x] Persistent GAAP Registry / Capability Index.
- [x] Public catalogue query/export and local JSON Lines transport.
- [x] Deterministic IPOS analysis and plan construction for currently supported request patterns.
- [x] Initial persistent Working Manager and dependency-wave schedule.
- [x] File-integrity AAVP.
- [x] Result-contract AAVP.
- [x] 90 Windows tests reported passed for 0.8.0.

## Next increments

### 1. DES — DARA Event System (proposed next)

- Define a versioned event envelope.
- Define task lifecycle events such as `TASK_READY`, `TASK_DISPATCHED`, `TASK_STARTED`, `TASK_COMPLETED`, `TASK_FAILED`, `TASK_CANCELLED`, and `VERIFICATION_COMPLETED`.
- Bind every event to request, Working, plan revision, and task identifiers.
- Persist an append-only event journal and make event handling idempotent.
- Define valid state transitions and reject impossible transitions.
- Update Working state from accepted events.
- Test ordering, duplicates, malformed events, persistence, and recovery after restart.

### 2. DPG — DARA Permission Gate (proposed)

- Resolve the requested component and capability against the trusted registry.
- Check permissions, policy, scope, user authorization, and confirmation requirements.
- Keep declared permissions distinct from granted permissions.
- Fail closed if policy or authorization state is missing or ambiguous.

### 3. DEM — DARA Execution Manager (proposed)

- Dispatch only tasks that are ready, authorized, and bound to trusted implementations.
- Support sequential and parallel work with bounded concurrency.
- Capture outputs, errors, timeouts, cancellation, and uncertain outcomes.
- Update the Working through DES events, not by bypassing its state machine.

### 4. Working lifecycle improvements

- Resume after interruption.
- Manage multiple Working spaces concurrently without mixing context.
- Add retry policy, resource limits, deadlines, and clear terminal states.
- Preserve plan revisions and reconcile results after uncertain failures.

### 5. DARA external protocol

- Formalize request submission, registry discovery, clarification, status, cancellation, and result retrieval.
- Add an adapter for AutoBridge only after explicit approval and without changing its engine.

### 6. Expand GAAP capabilities

- Add more AAAP, PASA, AI Agents, and AAVP only with clear manifests, trusted runtime bindings, permissions, limitations, and independent tests.

## Development rule

Complete and test each increment before building the next dependent layer. Keep a strict distinction between proposed, designed, implemented, automated-tested, and manually verified on Windows.
