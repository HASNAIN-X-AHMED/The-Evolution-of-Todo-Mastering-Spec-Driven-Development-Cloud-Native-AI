# Quickstart Guide: Todo AI Chatbot

## Overview
This guide provides step-by-step instructions to set up and run the Todo AI Chatbot application locally. The implementation follows a phased approach as outlined in the implementation plan.

## Prerequisites
- Python 3.11+
- Node.js 18+ (for frontend development)
- PostgreSQL (or access to Neon PostgreSQL)
- OpenAI API key
- Docker (optional, for containerized setup)

## Implementation Phases

### Phase 1: Database Setup
1. Set up PostgreSQL database:
   ```bash
   # Create database and user
   createdb todo_ai_chatbot
   ```

2. Set up environment variables:
   Create a `.env` file in the backend directory with the following:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/todo_ai_chatbot
   OPENAI_API_KEY=your_openai_api_key_here
   SECRET_KEY=your_secret_key_for_jwt_tokens
   DEBUG=True
   ```

3. Run database migrations:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   alembic upgrade head
   ```

4. Verify CRUD operations:
   ```bash
   # Run tests to verify database operations
   pytest tests/unit/database_tests.py
   ```

### Phase 2: MCP Server Development
1. Navigate to the backend directory and install dependencies:
   ```bash
   cd backend
   source venv/bin/activate
   ```

2. Initialize MCP SDK and implement task tools:
   ```bash
   # Run MCP server separately
   python -m mcp.server
   ```

3. Test MCP tools independently:
   ```bash
   # Run MCP-specific tests
   pytest tests/unit/mcp_tests.py
   ```

### Phase 3: Agent Integration
1. With the MCP tools implemented, configure the agent:
   ```bash
   # Test agent integration with MCP tools
   python -m agent.test_integration
   ```

2. Verify intent handling:
   ```bash
   # Run agent-specific tests
   pytest tests/unit/agent_tests.py
   ```

### Phase 4: API Development
1. Start the backend server (ensuring stateless operation):
   ```bash
   cd backend
   source venv/bin/activate
   uvicorn src.main:app --reload --port 8000
   ```

2. Verify chat endpoint functionality:
   ```bash
   # Test the chat endpoint
   curl -X POST http://localhost:8000/api/user123/chat \
     -H "Content-Type: application/json" \
     -d '{
       "message": "Add a meeting with John tomorrow at 2 PM",
       "conversation_id": null
     }'
   ```

### Phase 5: Frontend Implementation
1. Set up the frontend:
   ```bash
   cd frontend
   npm install
   ```

2. Configure environment variables:
   Create a `.env` file in the frontend directory with the following:
   ```env
   REACT_APP_API_BASE_URL=http://localhost:8000
   ```

3. Start the frontend development server:
   ```bash
   npm start
   ```

## Running the Complete Application
1. Start the database (Phase 1 completed)
2. Start MCP server (Phase 2 completed)
3. Start the backend server (Phase 4 - step 1)
4. In a new terminal, start the frontend server (Phase 5 - step 3)
5. Open your browser to `http://localhost:3000`

## API Usage Examples

### Starting a New Conversation
```bash
curl -X POST http://localhost:8000/api/user123/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Add a meeting with John tomorrow at 2 PM",
    "conversation_id": null
  }'
```

### Continuing a Conversation
```bash
curl -X POST http://localhost:8000/api/user123/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What do I have to do today?",
    "conversation_id": "conversation-id-from-previous-response"
  }'
```

## Key Components

### MCP Tools
The application uses MCP tools for all task operations:
- `add_task`: Creates new tasks
- `list_tasks`: Retrieves user's tasks
- `complete_task`: Marks tasks as completed
- `update_task`: Updates task properties
- `delete_task`: Removes tasks

### Agent Integration
The AI agent processes natural language and decides which MCP tools to call based on user intent.

### Data Model
The application uses a normalized data model with separate tables for:
- Tasks: User's todo items
- Conversations: Chat sessions
- Messages: Individual messages within conversations
- Users: Authentication and authorization

### Stateless Architecture
All server components maintain no in-memory state between requests. All state is persisted in the database, ensuring horizontal scalability and fault tolerance.

## Testing
To run backend tests:
```bash
pytest tests/
```

To run frontend tests:
```bash
npm test
```

## Troubleshooting
- If you get a database connection error, verify your `DATABASE_URL` is correct
- If AI responses are slow, check your OpenAI API key and quota
- For authentication issues, ensure the user_id in the API calls matches an existing user
- For statelessness issues, ensure no session data is stored in memory between requests