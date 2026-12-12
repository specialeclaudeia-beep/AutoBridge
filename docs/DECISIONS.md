# Architecture decisions

This file records decisions reflected in the current project design. Unresolved names and future modules are labelled as proposals.

## D-001 — Keep DARA independent of AutoBridge

**Status:** Accepted.  
**Decision:** DARA is developed and tested as a separate project. AutoBridge is not modified, started, or required for local DARA development. Any future integration requires explicit approval.  
**Reason:** Keep the existing AutoBridge engine separate and avoid mixing responsibilities or disrupting work on it.

## D-002 — GAAP is the umbrella family

**Status:** Accepted.  
**Decision:** GAAP (Global Automated AutoBridge Programs) is the family that includes AAAP, PASA, AI Agents, and AAVP.  
**Reason:** Distinguish the broad component family from the different kinds of programs and agents.

## D-003 — IPOS does not depend on an AI model

**Status:** Accepted.  
**Decision:** IPOS uses deterministic analysis and planning mechanisms. If it cannot resolve a required ambiguity, it asks the originating external AI for clarification instead of silently inventing an answer.  
**Reason:** Keep selection and orchestration independent of any particular model/provider.

## D-004 — Registry declaration is not execution permission

**Status:** Accepted.  
**Decision:** Component metadata, validation, runtime readiness, and authorization are separate concepts. Public catalogue access is read-only.  
**Reason:** Prevent a self-declared component or an external catalogue client from granting itself execution rights.

## D-005 — AAVP verification belongs in the plan

**Status:** Accepted.  
**Decision:** Verification is represented as explicit tasks in the dependency graph. A blocking verification prevents dependent work from becoming eligible until it passes. `INCONCLUSIVE` is not treated as `PASSED`.  
**Reason:** Make correctness checks visible and enforceable rather than informal end-of-process suggestions.

## D-006 — Public GitHub repository with a DARA-only branch

**Status:** Accepted by owner for this project setup.  
**Decision:** The repository `specialeclaudeia-beep/AutoBridge` remains public. DARA work is placed only on branch `AutoBridge-DARA`. The separate branch `AutoBridge` is not to be modified by DARA work.  
**Reason:** Keep project histories separate while using one repository.

## D-007 — DARA architecture naming

**Status:** Accepted in conversation.  
**Decision:** DARA means Delegation, Automation and Routing Architecture. GAAP means Global Automated AutoBridge Programs.  
**Reason:** Give the overall architecture and its component family clear names.

## Proposals still to confirm

- DES (DARA Event System) as the next event subsystem.
- DPG (DARA Permission Gate) as the permission subsystem.
- DEM (DARA Execution Manager) as the dispatch/execution subsystem.
- WAM (Working Administration Manager) as a possible Working lifecycle component.
- Whether to rename documentation references from “Capability Index” to “GAAP Registry” (the old name may remain as a descriptive alias).
