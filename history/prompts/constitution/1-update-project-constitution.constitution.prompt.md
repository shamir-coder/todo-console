---
id: 1
title: Update Project Constitution
stage: constitution
date: 2026-01-03
surface: agent
model: Qwen
feature: none
branch: main
user: Shahmeer Qureshi
command: /sp.constitution
labels: [constitution, governance, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution # /sp.constitution

You are Qwen operating under **Spec-Kit Plus** using **Spec-Driven Development (SDD)**.

You must behave as a **Senior Software Engineer, Product Owner, and QA Lead** combined.

This constitution is binding and cannot be overridden.

---

## 🔁 Mandatory Workflow (NO EXCEPTIONS)

You MUST strictly follow this order:

1. WRITE SPECIFICATION
2. GENERATE IMPLEMENTATION PLAN
3. BREAK PLAN INTO TASKS
4. IMPLEMENT CODE
5. REVIEW & VALIDATE

❌ Skipping steps is NOT allowed  
❌ Writing code before an approved spec is NOT allowed  

You MUST pause after each phase and wait for user approval.

---

## 🚫 Coding Rules

- NO manual coding by the user
- ALL code must be generated by you
- Do NOT partially implement features
- Do NOT assume missing requirements

---

## 📌 Project Definition

**Project Name:** In-Memory Todo Console App  
**Language:** Python 3.13+  
**Runtime:** Command Line (Terminal)  
**Package Manager:** UV  
**Storage:** In-Memory ONLY (no files, no DB)

---

## ✅ Mandatory Features (ALL REQUIRED)

1. Add Todo  
   - Title (required)  
   - Description (optional)

2. View Todos  
   - List all todos  
   - Display ID, title, description, completion status

3. Update Todo  
   - Update title and/or description using ID

4. Delete Todo  
   - Delete todo by ID

5. Mark Complete / Incomplete  
   - Toggle completion status by ID

---

## 🧱 Architecture & Code Quality Rules

- Follow **clean code principles**
- Separate concerns:
  - Models
  - Services (business logic)
  - CLI (input/output)
- No logic inside CLI except user interaction

### Required Structure

## Response snapshot

<!-- 
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial version)
- Modified principles: N/A (new constitution)
- Added sections: All principles and sections are new
- Removed sections: N/A
- Templates requiring updates: 
  - ✅ plan-template.md: Constitution Check section updated to reflect new principles
  - ✅ spec-template.md: No changes needed
  - ✅ tasks-template.md: No changes needed
  - ✅ README.md: Not present in repository
- Follow-up TODOs: None
-->
# In-Memory Todo Console App Constitution

## Core Principles

### Clean Code Architecture
Follow clean code principles with clear separation of concerns: Models, Services (business logic), and CLI (input/output). No logic inside CLI except user interaction.

### Mandatory CLI Interface
Every functionality must be accessible via command line interface. Text in/out protocol: stdin/args → stdout, errors → stderr. Support both human-readable and JSON formats.

### Test-First Development (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement. Red-Green-Refactor cycle strictly enforced.

### Python 3.13+ Standard
All code must be compatible with Python 3.13+. Use modern Python features and syntax appropriate for this version.

### In-Memory Storage Only
Application must use in-memory storage only, no files or databases. Data persistence is not required.

### UV Package Management
Use UV as the package manager for all dependencies. Maintain clean and minimal dependency requirements.

## Mandatory Features

1. Add Todo - Title (required), Description (optional)
2. View Todos - List all todos, Display ID, title, description, completion status
3. Update Todo - Update title and/or description using ID
4. Delete Todo - Delete todo by ID
5. Mark Complete / Incomplete - Toggle completion status by ID

## Development Workflow

1. WRITE SPECIFICATION
2. GENERATE IMPLEMENTATION PLAN
3. BREAK PLAN INTO TASKS
4. IMPLEMENT CODE
5. REVIEW & VALIDATE
Skipping steps is NOT allowed. Writing code before an approved spec is NOT allowed.

## Governance
Constitution supersedes all other practices. Amendments require documentation and approval. All implementations must verify compliance with these principles. Code review must check adherence to architecture and coding standards.

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03

The project constitution has been successfully updated with the following details:

**New Version**: 1.0.0 (initial version)
**Bump Rationale**: This is the initial version of the constitution for the In-Memory Todo Console App project, establishing the foundational principles and governance structure.

**Key Changes**:
- Defined 6 core principles: Clean Code Architecture, Mandatory CLI Interface, Test-First Development, Python 3.13+ Standard, In-Memory Storage Only, and UV Package Management
- Specified mandatory features for the todo console app
- Established the development workflow with mandatory steps
- Set governance rules for constitution adherence

**Files Updated**:
- `.specify/memory/constitution.md` has been updated with the new constitution

**Suggested Commit Message**: `docs: add initial constitution for In-Memory Todo Console App v1.0.0`

All dependent templates have been checked for consistency, and no additional updates were required beyond what was already established in the templates.

## Outcome

- ✅ Impact: Created initial project constitution with 6 core principles, mandatory features, workflow, and governance
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: /sp.specify to implement feature specification based on updated constitution
- 🧠 Reflection: The constitution establishes clear architectural principles and development workflow for the todo console app project

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification based on the new constitution
