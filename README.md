# DARA — Delegation, Automation and Routing Architecture

DARA is an independent architecture for understanding requests from external AI systems, planning work, selecting GAAP components, tracking work through Working spaces, and verifying results.

**DARA is developed independently of AutoBridge.** It must be testable without starting or modifying the AutoBridge engine. Any later integration requires explicit approval.

## Current status

- Base implementation: **AutoBridge Intelligence 0.8.0**.
- The project owner reported **90 tests passed on Windows** for the 0.8.0 baseline.
- The published source bundle adds an initial **DES 0.1.0** event-journal foundation.
- The combined source and DES suite currently passes **98 tests in the preparation environment (Python 3.13)**. The DES tests still need a Windows run.
- DES currently persists and notifies about events; it is not yet connected to Working state transitions.
- General execution engine, central permission gate, and AutoBridge integration are **not implemented**.

## Repository and branch policy

Repository: https://github.com/specialeclaudeia-beep/AutoBridge

- `AutoBridge-DARA`: DARA documentation and implementation.
- `AutoBridge`: separate AutoBridge project branch. Do not modify it as part of DARA work.

This repository is public. Do not commit credentials, API keys, personal data, private machine paths, or local environment files.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Glossary and naming](docs/GLOSSARY.md)
- [Current status](docs/STATUS.md)
- [Roadmap](docs/ROADMAP.md)
- [Architecture decisions](docs/DECISIONS.md)
- [Changelog](CHANGELOG.md)
- [Implementation source and technical documentation](implementation/README.md)

## Local development

Open PowerShell in `implementation\AutoBridge-Intelligence`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
```

The package declares Python 3.10 or newer and uses the Python standard library only.

## Core principle

IPOS decides what should be done, which components are suitable, in what order, and under which conditions. GAAP components perform only their assigned and authorized operations. AAVP components verify results. A declaration in the registry is not, by itself, permission to execute a component.
