---

description: "Task list for Todo AI Chatbot feature"
---

# Tasks: Todo AI Chatbot (Phase 3)

**Input**: Design documents from `/specs/002-ai-chatbot/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume web app structure - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 [P] Add OpenAI Agents SDK dependency to backend/requirements.txt
- [X] T002 [P] Add MCP SDK dependency to backend/requirements.txt
- [X] T003 [P] Add environment variables for AI services to backend/.env
- [X] T004 Create backend/src/mcp/ directory structure
- [X] T005 Create backend/src/agents/ directory structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Create Conversation model in backend/src/models/conversation.py
- [X] T007 Create Message model in backend/src/models/message.py
- [X] T008 Create conversation service in backend/src/services/conversation_service.py
- [X] T009 [P] Add database migration for conversation and message tables
- [X] T010 Create MCP server in backend/src/mcp/server.py
- [X] T011 Create MCP tools in backend/src/mcp/tools.py
- [X] T012 Create TodoAgent in backend/src/agents/todo_agent.py
- [X] T013 Create chat API endpoint in backend/src/api/chat.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Natural Language Task Creation (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list by typing natural language commands in the chat interface

**Independent Test**: The chatbot can successfully interpret and create tasks from various natural language inputs like "Add buy groceries to my list" or "Remind me to call mom tomorrow."

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T014 [P] [US1] Contract test for POST /api/chat endpoint in backend/tests/contract/test_chat_api.py
- [X] T015 [P] [US1] Integration test for task creation via chat in backend/tests/integration/test_chat_task_creation.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Implement add_task MCP tool in backend/src/mcp/tools.py
- [X] T017 [US1] Update TodoAgent to handle task creation intents in backend/src/agents/todo_agent.py
- [X] T018 [US1] Connect chat endpoint to TodoAgent in backend/src/api/chat.py
- [X] T019 [US1] Add frontend ChatPanel component in frontend/src/components/ChatPanel.jsx
- [X] T020 [US1] Connect frontend to chat API in frontend/src/services/chatService.js

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Natural Language Task Management (Priority: P2)

**Goal**: Allow users to view, update, complete, or delete tasks using natural language commands in the chat interface

**Independent Test**: The chatbot can interpret and execute commands like "Show me my tasks", "Mark the first task as done", or "Delete the meeting reminder."

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T021 [P] [US2] Contract test for task management via chat in backend/tests/contract/test_chat_management.py
- [X] T022 [P] [US2] Integration test for task management via chat in backend/tests/integration/test_chat_task_management.py

### Implementation for User Story 2

- [X] T023 [P] [US2] Implement list_tasks MCP tool in backend/src/mcp/tools.py
- [X] T024 [P] [US2] Implement complete_task MCP tool in backend/src/mcp/tools.py
- [X] T025 [P] [US2] Implement delete_task MCP tool in backend/src/mcp/tools.py
- [X] T026 [P] [US2] Implement update_task MCP tool in backend/src/mcp/tools.py
- [X] T027 [US2] Update TodoAgent to handle task management intents in backend/src/agents/todo_agent.py
- [X] T028 [US2] Enhance ChatPanel for task management responses in frontend/src/components/ChatPanel.jsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Context-Aware Conversations (Priority: P3)

**Goal**: Enable multi-turn conversations with the chatbot using pronouns and references that rely on conversation context

**Independent Test**: The chatbot correctly resolves contextual references like "it", "that", or "the previous one" based on the conversation history.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T029 [P] [US3] Contract test for context-aware commands in backend/tests/contract/test_context_commands.py
- [X] T030 [P] [US3] Integration test for context-aware conversations in backend/tests/integration/test_context_conversations.py

### Implementation for User Story 3

- [X] T031 [P] [US3] Enhance TodoAgent with context resolution in backend/src/agents/todo_agent.py
- [X] T032 [US3] Update conversation service to maintain context in backend/src/services/conversation_service.py
- [X] T033 [US3] Enhance ChatPanel for context-aware interactions in frontend/src/components/ChatPanel.jsx

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T034 [P] Documentation updates in docs/
- [X] T035 Code cleanup and refactoring
- [ ] T036 Performance optimization across all stories
- [ ] T037 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T038 Security hardening
- [X] T039 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/chat endpoint in backend/tests/contract/test_chat_api.py"
Task: "Integration test for task creation via chat in backend/tests/integration/test_chat_task_creation.py"

# Launch all models for User Story 1 together:
Task: "Implement add_task MCP tool in backend/src/mcp/tools.py"
Task: "Update TodoAgent to handle task creation intents in backend/src/agents/todo_agent.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence