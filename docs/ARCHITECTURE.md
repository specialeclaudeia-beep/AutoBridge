# DARA architecture

## Purpose

DARA (Delegation, Automation and Routing Architecture) is an independent infrastructure that accepts requests from external AI systems, interprets them deterministically, chooses available GAAP components, organizes tasks into Working spaces, and checks outputs.

DARA must remain functional and testable without AutoBridge. AutoBridge is a separate project and a possible future communication path only; it is not a development or runtime dependency at this stage.

## Main elements

### External AI systems

GPT, Claude, Gemini, or another client may consult the public GAAP Registry and submit a request. The originating client/session must remain identifiable so IPOS can return clarification questions and results to the correct sender.

### IPOS

IPOS is the deterministic request selector and planner. It extracts intent and parameters, checks what information is missing, searches discoverable technical information, selects components from the registry, builds a dependency graph, assigns priorities, and schedules verification tasks. It does not depend on an AI model. When it cannot resolve a genuinely ambiguous user choice, it asks the originating AI to clarify.

### GAAP Registry

The registry stores component manifests, categories, activation names, capabilities, input/output schemas, required permissions, dependencies, limitations, and lifecycle/runtime state. External clients receive a public view that excludes private runtime bindings and internal paths.

### Working

A Working is an independent workspace for one request. It stores the request, analysis, plan snapshot, tasks, dependencies, state, results, verification records, and revision history. Multiple Working spaces may coexist; independent tasks may be grouped into parallel execution waves.

### GAAP components

GAAP is the component family. It contains classic automated programs (AAAP), programs assisted by specialized AI (PASA), AI Agents, and verification programs (AAVP).

### AAVP

Verification components are selected by IPOS and represented as tasks in the same execution graph. A blocking verification must pass before dependent tasks are eligible. An inconclusive result is not a pass. Verification should be independent of the component whose output is being checked whenever possible.

## Intended request lifecycle

1. External client sends a structured request and original natural-language text.
2. IPOS interprets the request deterministically and extracts parameters.
3. IPOS resolves discoverable information and identifies missing or ambiguous values.
4. If clarification is required, the request waits for the originating client.
5. IPOS resolves required activation names against the current registry revision.
6. IPOS creates an execution graph with task dependencies, priorities, and AAVP verification tasks.
7. A Working stores and tracks the plan.
8. The future DES publishes task events; the future DPG checks permissions; the future DEM dispatches approved work to GAAP components.
9. Results and verification records update the Working and are returned to the originating client.

## Trust and safety boundaries

- A component manifest is a declaration, not proof of implementation or permission.
- Registration, validation, runtime readiness, and authorization are separate states.
- Only trusted runtime bindings may make a component executable.
- The public catalogue must not expose internal execution bindings, private machine paths, secrets, or granted credentials.
- Verification must distinguish structural contract validity from semantic truth, and a calculated hash from a trusted reference hash.
- No task should run merely because it appears in a plan.

## Implemented versus planned

Implemented in the 0.8.0 foundation: manifest validation, persistent Capability Index, read-only catalogue interface, deterministic IPOS analysis/planning, initial Working persistence/scheduling, file-integrity AAVP, and result-contract AAVP.

Planned, not yet implemented: full event-driven progression, centralized permissions, general task dispatch/execution, external transport integration through AutoBridge, advanced retries/recovery, and richer GAAP components.
