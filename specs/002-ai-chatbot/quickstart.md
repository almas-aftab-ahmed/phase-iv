# Quickstart Guide: Todo AI Chatbot

## Overview
This guide provides a quick introduction to the AI chatbot functionality for the Todo App, including setup and basic usage.

## Architecture
The AI chatbot consists of several components:
1. **Frontend Chat Panel**: React component for user interaction
2. **Backend Chat Endpoint**: API endpoint that processes chat requests
3. **AI Agent**: OpenAI-based agent that interprets natural language
4. **MCP Server**: Tool server that provides task manipulation capabilities
5. **Data Layer**: Conversation and message persistence

## Setup
1. Ensure the backend is running with the new chat endpoint
2. Verify that OpenAI API credentials are configured
3. Confirm MCP server is running and accessible to the AI agent
4. Access the chat panel through the frontend UI

## Basic Usage
1. Authenticate to the Todo App
2. Navigate to the chat panel
3. Type natural language commands like:
   - "Add buy groceries to my list"
   - "Show me my tasks"
   - "Mark the first task as done"
   - "Delete the meeting reminder"
4. The AI agent will process your request and respond accordingly

## Key Features
- Natural language task creation, viewing, updating, and deletion
- Context-aware conversations with reference resolution
- Persistent conversation history
- Integration with existing task management system
- Maintains all existing functionality alongside new chat features

## Integration Points
- Leverages existing authentication system
- Reuses existing task services and models
- Preserves all existing UI functionality
- Stores conversation data in new dedicated tables