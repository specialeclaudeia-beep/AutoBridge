# Project status — AutoBridge Intelligence 0.8.0 + DES 0.1.0

## Latest base version

**Package version:** 0.8.0  
**Windows result reported by the project owner for the 0.8.0 baseline:** 90 tests passed.  
**Preparation-environment result after adding DES:** 98 tests passed with Python 3.13. The eight DES tests have not yet been run on Windows.

## Implemented foundation

- Component manifest format and validator.
- Persistent GAAP Registry / Capability Index and public catalogue projection.
- Local JSON Lines catalogue interface (`AB_CATALOG_STDIO_1.0`).
- Deterministic IPOS analyzer and plan builder.
- Initial Working Manager with persisted Working records, dependency waves, and schedule inspection.
- `aavp.file_integrity`: read-only file checks and SHA-256 comparison.
- `aavp.contract`: output structure/type verification against registered contracts.
- `DES 0.1.0`: append-only JSONL event journal per Working, monotonic sequence numbers, bounded JSON payloads, local subscriptions, and callback error reporting.

## DES current limits

- DES is not yet connected to Working Manager lifecycle changes.
- DES notifications are in-process and subscriptions are not persisted.
- Event persistence is synchronized between threads in one process; multi-process coordination is not implemented.
- There is no transactional outbox yet, so DES is not the authoritative state-transition mechanism.
- DES does not authorize or execute tasks.

## Not implemented

- General-purpose GAAP execution engine.
- Central permission gate (DPG).
- Execution Manager (DEM).
- Full event-driven Working state machine.
- PASA / AI Agent runtime implementations as ready components.
- AutoBridge adapter or integration.

## Test history

| Milestone | Result |
|---|---:|
| 0.2.0 manifests | 12 tests |
| 0.4.0 catalogue transport | 33 tests |
| 0.5.0 IPOS | 48 tests |
| 0.6.0 file-integrity AAVP | 62 tests |
| 0.8.0 baseline | 90 tests reported on Windows |
| 0.8.0 + DES 0.1.0 | 98 tests passed in preparation environment |

Historical counts refer to the suite at each milestone, not cumulative totals. Always rerun the current suite after changes.
