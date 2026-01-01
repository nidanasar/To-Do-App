---
id: 001
title: Phase I Feature Specs Creation
stage: spec
date: 2026-01-01
surface: agent
model: claude-opus-4-5-20251101
feature: phase1
branch: master
user: nida.nasarr
command: /sp.specify
labels: ["spec", "phase1", "todo-app", "sdd", "features"]
links:
  spec: specs/phase1/
  ticket: null
  adr: null
  pr: null
files:
  - specs/phase1/00-global-decisions.md
  - specs/phase1/01-add-task.md
  - specs/phase1/02-view-list.md
  - specs/phase1/03-update-task.md
  - specs/phase1/04-delete-task.md
  - specs/phase1/05-toggle-complete.md
  - specs/phase1/checklists/requirements.md
tests:
  - N/A (specification phase, no implementation tests)
---

## Prompt

# Prompt for `sp.specify` — Phase I (In‑Memory Python Console Todo)

You are generating **Phase I feature specifications** only, under the project constitution.

## Constitution Constraints (must obey)
- **Phase I only**: Python console/CLI, **in‑memory storage only** (no file/DB persistence).
- **Basic features only**: Add, View List, Update, Delete, Toggle Complete.
- **No web/API/auth/AI/k8s/cloud**, no Docker, no Kafka/Dapr, no reminders/due dates/tags/priorities.
- Specs are the **single source of truth**. If unclear, ask questions before assuming.

## Task
Create the complete set of **Markdown feature specs** for Phase I.

## Output Requirements
Produce **separate Markdown sections** (or separate files if supported) for each feature:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Complete (toggle)

For **each feature spec**, include:
- **Overview**
- **User stories** (at least 2)
- **Acceptance criteria** (clear, testable bullets)
- **Inputs** (including validation rules)
- **Outputs** (exact console messages/examples where possible)
- **Edge cases & error handling**
- **Non-goals** (explicitly restate what is excluded)
- **Test scenarios** (Given/When/Then)

## Global Spec Decisions (must define once)
At the top, define and use consistently:
- The **CLI interaction style** (menu-driven or command-driven). Pick ONE and specify it.
- The **task data model**: `id`, `title`, `description`, `completed`
- The **ID strategy** (unique within runtime; deterministic behavior within a run)
- Any **standard error message format** and **exit/return behavior** (if applicable)

## Deliverable Structure
Return content ready to be saved as:
- `specs/phase1/01-add-task.md`
- `specs/phase1/02-view-list.md`
- `specs/phase1/03-update-task.md`
- `specs/phase1/04-delete-task.md`
- `specs/phase1/05-toggle-complete.md`

## Clarifying Questions (ask only if necessary)
If any of these are not predetermined, ask before writing specs:
- Menu-driven vs command-driven?
- Do we allow multi-word titles/descriptions?
- Should list show all tasks or pending first (or both via option)?
- Confirm ID format preference (integer increment vs UUID-like string).

## Response snapshot

Created complete Phase I specification suite with 6 files:

**Global Decisions (00-global-decisions.md)**:
- Menu-driven CLI interface (numbered options 1-6)
- Task model: id (int), title (1-100 chars), description (0-500 chars), completed (bool)
- Sequential integer IDs starting at 1, never reused after deletion
- Standard error format: "Error: [message]"
- Standard success format: "Success: [action]"

**Feature Specs**:
1. **01-add-task.md**: Create tasks with title (required) and description (optional)
2. **02-view-list.md**: Display all tasks with [x]/[ ] status indicators
3. **03-update-task.md**: Modify title/description, Enter to keep existing values
4. **04-delete-task.md**: Permanently remove tasks, IDs never reused
5. **05-toggle-complete.md**: Flip completion status between true/false

**Quality Checklist**: All validation items passed, ready for `/sp.plan`

## Outcome

- ✅ Impact: Complete Phase I specification ready for planning phase
- 🧪 Tests: N/A (specification phase)
- 📁 Files: 7 files created in specs/phase1/
- 🔁 Next prompts: `/sp.plan` to create implementation design
- 🧠 Reflection: Made reasonable defaults for all decisions (menu-driven, integer IDs, validation limits) without needing clarification questions

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - all specs complete with required sections
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
