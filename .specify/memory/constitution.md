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