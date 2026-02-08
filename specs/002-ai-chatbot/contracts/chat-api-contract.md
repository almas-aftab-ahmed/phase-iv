# Chat API Contract

## POST /api/chat

Initiates or continues a conversation with the Todo AI agent.

### Request
```json
{
  "message": "Add buy groceries to my list",
  "conversation_id": "uuid-string (optional)"
}
```

**Headers**:
- Authorization: Bearer {token}

**Parameters**:
- message (required): The user's message to the AI agent
- conversation_id (optional): Existing conversation ID to continue; if omitted, a new conversation is started

### Response
```json
{
  "response": "I've added 'buy groceries' to your task list.",
  "conversation_id": "uuid-string",
  "message_id": "uuid-string"
}
```

**Success Response (200 OK)**:
- response: The AI agent's response to the user's message
- conversation_id: The ID of the conversation (new or existing)
- message_id: The ID of the message just processed

**Error Responses**:
- 400 Bad Request: Invalid request format
- 401 Unauthorized: Missing or invalid authentication token
- 422 Unprocessable Entity: Unable to process the request due to semantic errors
- 500 Internal Server Error: Unexpected server error

### Authentication
This endpoint requires a valid authentication token in the Authorization header. The system verifies that the user has access to the specified conversation.

### Behavior
1. Validates the user's authentication
2. Creates or retrieves the conversation based on conversation_id
3. Adds the user's message to the conversation history
4. Passes the conversation context to the TodoAgent
5. Returns the agent's response and conversation identifiers