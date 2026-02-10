# Todo App Backend

A FastAPI-based backend for a todo application with authentication and AI chatbot functionality.

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- PostgreSQL (for production) or SQLite (for development)

### 2. Environment Setup
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your configuration
# Set DATABASE_URL and OPENAI_API_KEY
```

### 3. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Database Setup
```bash
# Create and initialize the database
python init_db.py
```

### 5. Run the Server
```bash
# Method 1: Using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Method 2: Using python
python main.py
```

## Available Endpoints

### Authentication
- `POST /api/auth/signup` - Register a new user
- `POST /api/auth/signin` - Login to get access token

### Chatbot
- `POST /api/chat` - Public chat endpoint
- `POST /api/user/chat` - Authenticated chat endpoint

### Todos
- `GET /api/todos/` - Get all todos for current user
- `POST /api/todos/` - Create a new todo
- `GET /api/todos/{id}` - Get a specific todo
- `PUT /api/todos/{id}` - Update a specific todo
- `DELETE /api/todos/{id}` - Delete a specific todo

### Health Check
- `GET /health` - Check if the server is running

## Testing

### Run Tests
```bash
# Run the database initialization test
python -m pytest tests/
```

### Manual Testing
After starting the server, you can test the endpoints using curl or Postman:

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test signup
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'

# Test chat endpoint
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'
```

## Configuration

### Environment Variables
- `DATABASE_URL`: Database connection string (PostgreSQL recommended for production)
- `SECRET_KEY`: Secret key for JWT tokens (use a strong random key in production)
- `OPENAI_API_KEY`: OpenAI API key for chatbot functionality

### Recommended Production Settings
For production deployment, make sure to:
1. Use a strong `SECRET_KEY`
2. Use PostgreSQL instead of SQLite
3. Enable HTTPS
4. Set proper CORS origins instead of wildcard (*)
5. Use environment-specific configurations

## Troubleshooting

### Common Issues
1. **Database Connection Error**: Ensure your DATABASE_URL is correctly configured
2. **Authentication Error**: Check that SECRET_KEY is set in your environment
3. **OpenAI Error**: Verify that OPENAI_API_KEY is set and valid

### Reset Database
If you need to reset the database:
```bash
# Simply delete the SQLite file if using SQLite
rm ./todo_app.db

# Then reinitialize
python init_db.py
```