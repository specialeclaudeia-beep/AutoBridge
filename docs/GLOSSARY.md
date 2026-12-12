# DARA and GAAP glossary

The terms below reflect the current project vocabulary. Names described as proposed remain provisional until explicitly accepted.

| Term | Expansion | Meaning | Status |
|---|---|---|---|
| DARA | Delegation, Automation and Routing Architecture | Overall architecture that receives requests, delegates work, and routes tasks. | Accepted |
| GAAP | Global Automated AutoBridge Programs | Umbrella family of automated programs and intelligent components. | Accepted |
| AAAP | AutoBridge Automated Assistance Program | Deterministic automated program without an integrated AI model. | Accepted |
| PASA | Program Assisted by a Specialized Agent | Program that integrates or uses a specialized AI. | Accepted |
| AI Agent | No acronym expansion | A genuine AI-based agent with interpretation and reasoning capabilities. | Accepted category |
| AAVP | AutoBridge Automated Verification Program | Program that checks results, integrity, or conformance. | Accepted |
| IPOS | Intelligent Prioritization and Organisation Selector | Deterministic selector/planner that interprets requests, selects components, organizes tasks, priorities, dependencies, and verification. | Accepted name |
| Working | — | Independent workspace holding one request's plan, tasks, status, results, and verification history. | Accepted concept |
| GAAP Registry | — | Registry/catalogue of component manifests and available capabilities. | Working name |
| DES | DARA Event System | Proposed system for task events and Working state transitions. | Proposed |
| DPG | DARA Permission Gate | Proposed central permission-checking component. | Proposed |
| DEM | DARA Execution Manager | Proposed task dispatch and execution manager. | Proposed |
| WAM | Working Administration Manager | Proposed Working lifecycle administration component. | Proposed |

## Important classification

GAAP is the umbrella family. AAAP, PASA, AI Agents, and AAVP describe different component roles. AAVP is included as a GAAP verification category; verification does not itself grant execution permission.

## Naming notes

The word "AutoBridge" appears in several historical expansions because the initial concept was framed around AutoBridge. This does not make the separate AutoBridge engine a dependency of DARA. DARA remains independently runnable and testable.
