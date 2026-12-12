# Project status — AutoBridge Intelligence 0.8.0

## Latest confirmed version

**Version:** 0.8.0  
**Windows test result reported by the project owner:** 90 tests passed.  
**Manual verification:** file-integrity AAVP invocation on Windows returned `PASSED` / `SHA256_MATCH` when compared with a reference hash calculated from the same local file. This verifies hash calculation and comparison, not provenance or authenticity of an external download.

## Implemented components

### AAAP

- `aaap.files` — read-only filename/folder-name search under an explicitly supplied root.
- `aaap.system` — basic system information and listing of explicitly exposed system actions.

### AAVP

- `aavp.file_integrity` — read-only checks for file existence, regular-file status, readability, size, and SHA-256. Paths outside the designated root and symbolic links are rejected. Without an independently trusted reference hash, the verification result is inconclusive.
- `aavp.contract` — validates output structure and types against the producer capability's registered output schema. It validates contract conformance, not semantic truth.

### Infrastructure

- Component manifest format and validator.
- Persistent GAAP Registry / Capability Index and public catalogue projection.
- Local JSON Lines catalogue interface (`AB_CATALOG_STDIO_1.0`).
- Deterministic IPOS analyzer and plan builder.
- Initial Working Manager with persisted Working records, dependency waves, and schedule inspection.

## Known limitations

- Working organizes and tracks plans but does not generally execute GAAP tasks yet.
- The event system that advances Working state from component events is not implemented.
- Central permission gate and general dispatch/execution engine are not implemented.
- The catalogue demo client is local; it is not yet connected to an external AI through AutoBridge.
- PASA and AI Agent implementations have not yet been added as ready components.

## Version history (reported milestones)

| Version | Milestone | Test result reported at the time |
|---|---|---:|
| 0.1.0 | Initial Python foundation and basic AAAP system/files | Linux unit tests passed; first Windows launch later confirmed |
| 0.2.0 | Universal component manifests and validation | 12 tests |
| 0.3.0 | Persistent capability index | Index status and search checked on Windows |
| 0.4.0 | JSON Lines catalogue transport and demo client | 33 tests |
| 0.5.0 | Deterministic IPOS analyzer and plan builder | 48 tests |
| 0.6.0 | File-integrity AAVP | 62 tests; manual SHA-256 test on Windows |
| 0.7.0 | Initial Working Manager | Working creation and schedule checked on Windows |
| 0.8.0 | Result-contract AAVP and catalogue resolution | 90 tests |

The test totals are historical reports for those versions, not cumulative test counts. Re-run the current suite after changing code. Do not describe planned features as operational.
