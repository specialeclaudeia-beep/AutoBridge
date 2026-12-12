# Changelog

Notable changes for each AutoBridge Intelligence version.

## 0.8.0

- Added `aavp.contract`, a result-contract verifier that validates returned data against a capability's declared output schema.
- Integrated the contract verifier into the GAAP Registry and IPOS plan resolution.
- User-reported Windows verification: 90 unit tests passed.

## 0.7.0

- Added the initial persistent Working Manager.
- Added dependency waves and Working schedule inspection.
- Working remains plan-only; no general GAAP execution engine is included.

## 0.6.0

- Added `aavp.file_integrity` for read-only file checks and SHA-256 comparison.
- The verifier reports inconclusive when no trusted reference hash is supplied.

## 0.5.0

- Added deterministic IPOS request analysis and plan construction.

## 0.4.0

- Added JSON Lines catalogue transport and an external-client demo.

## 0.3.0

- Added the persistent Capability Index and public catalogue operations.

## 0.2.0

- Added universal component manifests and manifest validation.

## 0.1.0

- Added the initial Python foundation and basic system/files AAAP components.
