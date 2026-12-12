# DARA — Delegation, Automation and Routing Architecture

DARA is an independent architecture for understanding requests from external AI systems, planning work, selecting GAAP components, tracking execution through Working spaces, and verifying results.

**DARA is developed independently of AutoBridge.** It must be testable without starting or modifying the AutoBridge engine. Any later integration requires explicit approval.

## Current status

- Latest documented implementation: **AutoBridge Intelligence 0.8.0**
- Windows test result reported by the project owner: **90 tests passed**
- Implemented foundation: GAAP Registry / Capability Index, deterministic IPOS request analysis and plan creation, Working Manager (initial planning and persistence), and two AAVP components.
- General-purpose execution engine, central permission gate, event system, and AutoBridge integration are **not implemented yet**.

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

## Local development

Use Python 3.10 or newer (the project has been tested by its owner on Windows with Python 3.15):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
```

The source snapshot for version 0.8.0 is maintained in the local development package at present; this initial GitHub commit publishes the project documentation. The code snapshot will be added separately after the source tree is reviewed for public-repository hygiene.

## Core principle

IPOS decides what should be done, which components are suitable, in what order, and under which conditions. GAAP components perform only their assigned and authorized operations. AAVP components verify results. A declaration in the registry is not, by itself, permission to execute a component.
