# Changelog

## DES 0.1.0 — initial foundation (work in progress)

- Added `DAREventSystem`, a per-Working append-only JSONL event journal.
- Added versioned envelopes, unique event IDs, monotonic sequence numbers, and bounded JSON payloads.
- Added local subscriptions with event-type filtering and callback error reporting.
- Added tests for persistence, sequencing, cursors, duplicates, validation, subscriptions, and thread concurrency.
- No Working lifecycle integration, permissions, or task execution.

## 0.8.0 — AAVP Result Contract Verifier

- Added `aavp.contract.validate`, validating results against output schemas registered in the Capability Index.
- Integrated the contract verifier into the registry and IPOS plan resolution.
- The project owner reported 90 Windows tests passed for this baseline.

## 0.7.0 — Working Manager

- Added persistent Working spaces, dependency waves, and schedule inspection.
- Working remains plan-only; no general GAAP execution engine is included.

## 0.6.0 — File Integrity AAVP

- Added read-only file checks and SHA-256 comparison.
- Reports inconclusive when no trusted reference hash is supplied.

## 0.5.0 — IPOS

- Added deterministic request analysis and plan construction.

## 0.4.0 — Catalogue transport

- Added JSON Lines catalogue transport and a demo client.

## 0.3.0 — Capability Index

- Added persistent component discovery and catalogue operations.

## 0.2.0 — Component manifests

- Added universal component manifests and validation.

## 0.1.0 — Initial foundation

- Added the initial Python foundation and basic system/files AAAP components.
