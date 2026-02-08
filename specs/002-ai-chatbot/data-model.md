# Data Model: Todo AI Chatbot

## Overview
This document defines the data models required for the AI chatbot functionality, extending the existing Todo App data model.

## New Entities

### Conversation
Represents a single session of interaction between user and AI agent.

**Fields**:
- id: UUID (primary key)
- user_id: UUID (foreign key to User)
- created_at: DateTime (timestamp when conversation started)
- updated_at: DateTime (timestamp when conversation was last updated)
- title: String (optional, auto-generated from first message)

**Relationships**:
- One-to-Many: Conversation → Messages
- Many-to-One: Conversation ← User

**Validation Rules**:
- user_id must reference an existing user
- created_at and updated_at are automatically set by the system

### Message
Represents a single exchange in a conversation (either from user or AI agent).

**Fields**:
- id: UUID (primary key)
- conversation_id: UUID (foreign key to Conversation)
- role: Enum ('user' | 'assistant')
- content: Text (the actual message content)
- timestamp: DateTime (when the message was sent/received)
- metadata: JSON (optional, for storing additional context)

**Relationships**:
- Many-to-One: Message ← Conversation
- One-to-Many: Message → (potentially future context references)

**Validation Rules**:
- conversation_id must reference an existing conversation
- role must be either 'user' or 'assistant'
- content must not be empty
- timestamp is automatically set by the system

## Updated Relationships
The new entities integrate with existing User and Task entities as follows:
- Conversation connects to User (many-to-one)
- The AI agent will interact with existing Task entities through MCP tools
- All operations maintain the existing user-task ownership relationships