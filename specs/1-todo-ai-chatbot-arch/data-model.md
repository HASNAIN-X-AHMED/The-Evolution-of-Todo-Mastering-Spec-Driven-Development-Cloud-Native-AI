# Data Model: Todo AI Chatbot

## Entity: Task
**Description**: Represents a user's todo item with attributes like title, description, due date, priority, status, and user association

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the task
- `user_id`: UUID (Foreign Key) - Links to the user who owns the task
- `title`: String (255) - The main title/description of the task
- `description`: Text (Optional) - Extended description of the task
- `due_date`: DateTime (Optional) - When the task is due
- `priority`: Enum (low, medium, high) - Priority level of the task
- `status`: Enum (pending, in_progress, completed, cancelled) - Current status of the task
- `created_at`: DateTime - Timestamp when the task was created
- `updated_at`: DateTime - Timestamp when the task was last updated
- `completed_at`: DateTime (Optional) - Timestamp when the task was completed

**Validation Rules**:
- `user_id` must exist in the users table
- `title` must not be empty
- `due_date` must be in the future if provided
- `status` transitions must follow valid paths (pending → in_progress → completed/cancelled)

## Entity: Conversation
**Description**: Represents a session of interaction between a user and the AI assistant, containing multiple messages

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the conversation
- `user_id`: UUID (Foreign Key) - Links to the user who owns the conversation
- `title`: String (255) - Auto-generated title based on first message or user-provided
- `created_at`: DateTime - Timestamp when the conversation was started
- `updated_at`: DateTime - Timestamp when the conversation was last updated
- `is_active`: Boolean - Whether the conversation is currently active

**Validation Rules**:
- `user_id` must exist in the users table
- `title` must not be empty
- `is_active` defaults to true when created

## Entity: Message
**Description**: Represents an individual message in a conversation, either from the user or the assistant

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the message
- `conversation_id`: UUID (Foreign Key) - Links to the conversation this message belongs to
- `sender_type`: Enum (user, assistant) - Who sent the message
- `content`: Text - The actual content of the message
- `timestamp`: DateTime - When the message was sent
- `message_type`: Enum (text, command, confirmation, error) - Type of message for UI rendering

**Validation Rules**:
- `conversation_id` must exist in the conversations table
- `content` must not be empty
- `timestamp` defaults to current time when created

## Entity: User
**Description**: Represents an authenticated user account with associated tasks and conversations

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `username`: String (50) - Unique username for the user
- `email`: String (255) - User's email address
- `password_hash`: String (255) - Hashed password for authentication
- `created_at`: DateTime - When the user account was created
- `updated_at`: DateTime - When the user account was last updated
- `is_active`: Boolean - Whether the account is active

**Validation Rules**:
- `username` must be unique
- `email` must be unique and valid email format
- `password_hash` must exist for registered users
- `is_active` defaults to true when created

## Relationships
- **User → Task**: One-to-Many (One user has many tasks)
- **User → Conversation**: One-to-Many (One user has many conversations)
- **Conversation → Message**: One-to-Many (One conversation has many messages)

## Indexes
- `tasks.user_id`: Index for efficient user task retrieval
- `tasks.status`: Index for filtering by status
- `tasks.due_date`: Index for sorting by due date
- `conversations.user_id`: Index for efficient user conversation retrieval
- `messages.conversation_id`: Index for efficient conversation message retrieval
- `messages.timestamp`: Index for chronological message ordering

## Stateless Design Notes
All data is persisted in the database to maintain the stateless constraint. Server components do not store any session or conversation state in memory. All state required for operation is retrieved from the database as needed.