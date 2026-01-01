<!--
Sync Impact Report
===================
Version change: N/A → 1.0.0 (initial ratification)
Modified principles: N/A (initial creation)
Added sections:
  - 0. Purpose
  - 1. Non-Negotiables (Hard Constraints) with 4 principles
  - 2. Required Workflow (SDD Loop)
  - 3. Phase I Scope (Allowed vs Not Allowed)
  - 4. Functional Rules (Phase I)
  - 5. Quality Standards (Phase I)
  - 6. Required Deliverables (Phase I Evidence)
  - 7. Definition of Done (Phase I)
  - Governance
Removed sections: N/A (initial creation)
Templates requiring updates: ✅ N/A (initial constitution, templates aligned)
Follow-up TODOs: None
-->

# Constitution — Phase I: In-Memory Python Console Todo (Basic)

## 0. Purpose

Define the **non-negotiable rules** to deliver **Phase I only**: a Python console/CLI Todo app using **Spec-Driven Development** and **phase gating**.

## Core Principles

### I. Spec-Driven Implementation Only

- Every Phase I feature MUST have a Markdown **spec** with user stories + acceptance criteria.
- Specs are the source of truth.
- No implementation work may proceed without an approved spec.

### II. No Manual Implementation Coding

- Humans may not write or edit implementation code directly.
- Fixes happen by **updating specs/plans/tasks** and regenerating.
- Human role is limited to: providing requirements, reviewing generated code, running commands.

### III. Phase Gating

- Only Phase I scope is allowed.
- No Phase II+ work (auth/web/persistence/AI/k8s/cloud) may be started.
- Scope expansion requires constitutional amendment.

### IV. Single Source of Truth / Precedence

1. Phase I Constitution (this file)
2. Phase I feature specs
3. Phase I plan
4. Phase I tasks
5. Generated code

## Required Workflow (SDD Loop)

All work MUST follow:

1. **Specify (WHAT):** write/update Phase I feature specs (stories + acceptance criteria).
2. **Plan (HOW):** derive a simple design (modules, interfaces, data model).
3. **Tasks (BREAKDOWN):** small, testable tasks.
4. **Implement (CODE):** generate only what tasks authorize.
5. **Verify:** run checks/tests and validate against acceptance criteria.
6. **Iterate by Specs:** failures → update specs/plans/tasks, then regenerate.

Rule: **No task = no code.**

## Phase I Scope

### Allowed

- **Python** console/CLI application
- **In-memory storage only** (data resets on exit)
- **Basic features only:**
  - Add Task
  - View Task List
  - Update Task
  - Delete Task
  - Mark Complete (toggle)

### Not Allowed (explicit)

- Any persistence (files, SQLite, Postgres, etc.)
- Web UI, web API, REST, sockets
- Authentication/authorization
- AI/chatbot features
- Docker/Kubernetes/Helm/Kafka/Dapr
- Background schedulers, reminders, notifications

## Functional Rules (Phase I)

1. **Task Model (minimum)**
   - `id` (unique within runtime)
   - `title` (required, non-empty)
   - `description` (optional)
   - `completed` (boolean)

2. **Identifier Rules**
   - IDs MUST be deterministic within a run (no collisions).
   - Commands that reference a task MUST use the identifier.
   - IDs MUST NOT be reused after task deletion.

3. **CLI Interaction**
   - Provide a clear command menu or command-driven interface (defined in specs).
   - Invalid input MUST produce a clear error + next step guidance.

## Quality Standards (Phase I)

- **Input validation**: required fields, valid IDs, safe updates.
- **No silent failures**: every operation MUST report success/failure.
- **Deterministic behavior**: same inputs MUST produce predictable outputs.
- **Testing (minimum)**: tests for core domain/business logic (task add/update/delete/toggle).

## Required Deliverables (Phase I Evidence)

Phase I is complete only if the repo includes:

1. `.specify/memory/constitution.md` (this file)
2. `specs/phase1/` — Markdown specs for each Phase I feature
3. `specs_history/phase1/` — versioned/timestamped spec iterations
4. Generated source code in a clear structure
5. `README.md` — setup + run + usage examples for Phase I
6. `CLAUDE.md` — instructions to generate/verify Phase I from specs

## Definition of Done (Phase I)

Phase I is "Done" only when:

- All Phase I basic features meet acceptance criteria in their specs
- Implementation is generated from specs/tasks (no manual code edits)
- Tests/verification steps pass
- App is demoable from the console exactly within Phase I scope

## Governance

- This Constitution supersedes all other development practices for Phase I.
- Amendments require:
  1. Written justification with rationale
  2. Version increment following semantic versioning
  3. Update to `LAST_AMENDED_DATE`
  4. PHR documenting the change
- All code reviews MUST verify compliance with these principles.
- Non-compliance MUST be flagged and resolved before merge.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
