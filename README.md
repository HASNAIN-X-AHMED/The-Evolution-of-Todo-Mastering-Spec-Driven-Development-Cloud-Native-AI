# Evolution of Todo - Full Stack Application

This is a full-stack todo application with AI chatbot capabilities built with:
- Backend: FastAPI + JWT authentication
- Frontend: React + Next.js + TypeScript
- Database: PostgreSQL (via Neon)

## Features
- User authentication (signup/login)
- Todo management (create, read, update, delete)
- AI-powered chatbot assistant
- Responsive UI with beautiful animations

## Prerequisites
- Node.js (v18 or higher)
- Python (v3.8 or higher)
- pip (Python package manager)

## Setup Instructions

### Backend Setup
1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables by creating a `.env` file:
```env
SECRET_KEY=your-super-secret-jwt-key-here
AUTHENTICATION_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
DATABASE_URL=your-database-url
OPENAI_API_KEY=your-openai-api-key (if using AI features)
```

4. Start the backend server:
```bash
python run_server.py
```
The backend will run on `http://127.0.0.1:8000`

### Frontend Setup
1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file with:
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

4. Start the frontend development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3002` (or another available port).

## API Endpoints

### Authentication
- `POST /api/auth/signup` - User registration
- `POST /api/auth/signin` - User login
- `GET /api/auth/me` - Get current user info (requires JWT token)

### Todo Management
- `GET /api/todos` - Get all user todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/{id}` - Update a todo
- `DELETE /api/todos/{id}` - Delete a todo

### AI Chatbot
- `POST /api/user/chat` - Chat with the AI assistant
- `GET /api/user/tasks` - Get user tasks via AI
- `POST /api/user/tasks` - Create tasks via AI

## Environment Variables

### Backend (.env)
- `SECRET_KEY` - JWT secret key for token signing
- `AUTHENTICATION_ALGORITHM` - JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time (default: 60)
- `DATABASE_URL` - PostgreSQL database connection string
- `OPENAI_API_KEY` - OpenAI API key (for AI features)

### Frontend (.env.local)
- `NEXT_PUBLIC_BACKEND_URL` - Backend API URL (default: http://localhost:8000)

## Running the Application

1. Start the backend server: `cd backend && python run_server.py`
2. Start the frontend server: `cd frontend && npm run dev`
3. Open your browser and navigate to `http://localhost:3002`
4. Sign up or log in to start using the application

## Troubleshooting

### Common Issues
- If the frontend gives CORS errors, make sure the backend is running on the same URL specified in NEXT_PUBLIC_BACKEND_URL
- If authentication fails, check that SECRET_KEY is properly set in the backend .env file
- If database connections fail, verify your DATABASE_URL is correct

### Port Conflicts
- Backend runs on port 8000 by default
- Frontend runs on port 3002 by default (or first available port)
- Adjust ports in run_server.py and frontend config if needed

## Project Structure
```
todu-app/
├── backend/
│   ├── main.py             # Main FastAPI application
│   ├── auth.py             # Authentication utilities
│   ├── db.py               # Database configuration
│   ├── models/             # Database models
│   ├── api/                # API route definitions
│   ├── requirements.txt    # Python dependencies
│   └── run_server.py       # Server startup script
└── frontend/
    ├── src/
    │   ├── app/            # Next.js app directory
    │   ├── components/     # React components
    │   ├── context/        # React context providers
    │   └── services/       # API service functions
    ├── package.json        # Node.js dependencies
    └── .env.local          # Environment variables
```
