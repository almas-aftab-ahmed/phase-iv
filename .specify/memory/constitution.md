<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: I. Modular Architecture → Extended with AI chatbot considerations; IV. Future-Ready Design → Updated to reflect Phase 3 implementation
Added sections: Agent-First Design, Persistence Rule, Security for Chatbot
Removed sections: None
Templates requiring updates: ✅ plan-template.md, ✅ spec-template.md, ✅ tasks-template.md
Follow-up TODOs: None
-->
# TodoFullStackApp Constitution

## Core Principles

### I. Modular Architecture
All components must be modular and independently testable; Backend services and frontend components should be designed with clear separation of concerns; Each module must have a well-defined interface and purpose. AI chatbot components must integrate seamlessly without disrupting existing architecture.

### II. Full-Stack Integration
Backend (Python FastAPI + SQLModel + Neon PostgreSQL) and Frontend (React) must work seamlessly together; API contracts must be clearly defined and maintained; Proper authentication via Better Auth must be implemented consistently; New chatbot interfaces must integrate with existing authentication and data structures.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced for all features and bug fixes; All AI chatbot functionality must have comprehensive test coverage.

### IV. Non-Destructive Extension
This phase EXTENDS the existing Full-Stack Todo App (Phase 2); No existing functionality may be removed or broken; Existing REST APIs MUST remain unchanged; Existing frontend task UI MUST remain functional; Existing database tables MUST remain intact; Chatbot is an ADDITIONAL interface that reuses existing task services.

### V. Future-Ready Design
Code must be structured to accommodate future AI enhancements; Clear folder structure and extensible architecture required; Modularity should allow easy addition of new features without major refactoring; AI logic MUST reuse existing task services; New files may be added; existing files may only be minimally modified to support chatbot integration.

### VI. Maintainability
Code must be clean, well-documented, and follow consistent patterns; Naming conventions and code organization must be standardized; Technical debt should be addressed promptly; Documentation must be updated to include chatbot functionality.

### VII. Agent-First Design
All natural language interpretation handled by AI agents; Agents may only act through MCP tools; MCP tools must be stateless; Agent implementations must follow strict security and privacy guidelines.

### VIII. Persistence Rule
Conversation state must persist in database; No in-memory session storage; All chatbot interactions must be logged and retrievable according to privacy regulations.

### IX. Security-First Approach
Security considerations must be integrated from the start; Authentication and authorization properly implemented; Input validation and sanitization applied consistently; Authentication is required for chat usage; Agent must act only on authenticated user data; All AI interactions must be secured and auditable.

## Technology Stack Requirements

Backend: Python FastAPI + SQLModel + Neon PostgreSQL; Frontend: React (with potential ChatKit stub for Phase 3 uniformity); Authentication: Better Auth; Folder structure must be organized for future chatbot integration; AI/ML components must integrate with existing stack.

## Development Workflow

All features must follow the Add, Update, Delete, Complete, List tasks pattern; Code reviews required for all pull requests; CI/CD pipeline must pass all tests before merging; Documentation must be updated with each feature; All AI chatbot features must be tested with real user scenarios.

## Governance

Constitution supersedes all other practices; Amendments require documentation and team approval; All PRs/reviews must verify compliance with these principles; Code must be ready for agent integration in Phase 3; All changes must maintain backward compatibility.

**Version**: 1.1.0 | **Ratified**: 2026-02-08 | **Last Amended**: 2026-02-08