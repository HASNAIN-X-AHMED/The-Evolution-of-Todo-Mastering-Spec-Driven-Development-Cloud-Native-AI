# Evolution of Todo - Full Stack Application

A full-stack todo application built with Next.js (frontend) and FastAPI (backend) featuring authentication, task management, and AI chatbot functionality.

## Features

- **Authentication**: Secure JWT-based authentication with signup/login
- **Task Management**: Create, read, update, and delete tasks
- **AI Chatbot**: Interactive AI assistant for task management
- **Responsive UI**: Beautiful, modern UI with glassmorphism effects
- **Secure**: Proper authentication and authorization

## Tech Stack

- **Frontend**: Next.js 14+, TypeScript, Tailwind CSS, Framer Motion
- **Backend**: FastAPI, SQLModel, SQLite
- **Authentication**: JWT tokens with secure password hashing
- **Database**: SQLite (with support for PostgreSQL)

## Installation & Setup

### Prerequisites

- Node.js (v18 or higher)
- Python (v3.8 or higher)
- pip

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd todu-app
   ```

2. **Install dependencies**
   ```bash
   npm run install
   ```

3. **Set up environment variables**

   Backend (create `backend/.env`):
   ```
   SECRET_KEY=your-super-secret-key-change-in-production
   DATABASE_URL=sqlite:///./todo_app.db
   JWT_SECRET_KEY=your-jwt-secret-key-change-in-production
   JWT_SECRET=your-jwt-secret-change-in-production
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

   Frontend (create `frontend/.env.local`):
   ```
   NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
   BACKEND_URL=http://localhost:8000
   ```

4. **Run the application in development mode**
   ```bash
   npm run dev
   ```

   This will start both the backend (on port 8000) and frontend (on port 3000).

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API docs: http://localhost:8000/docs

## Scripts

- `npm run dev` - Start both backend and frontend in development mode
- `npm run dev:backend` - Start only the backend server
- `npm run dev:frontend` - Start only the frontend server
- `npm run start` - Start both in production mode
- `npm run start:backend` - Start only the backend in production mode
- `npm run start:frontend` - Start only the frontend in production mode

## Project Structure

```
todu-app/
├── backend/                 # FastAPI backend
│   ├── api/                # API routes
│   ├── models/             # Database models
│   ├── auth.py             # Authentication utilities
│   ├── db.py               # Database configuration
│   └── main.py             # Main application entry point
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # App Router pages
│   │   ├── components/    # Reusable components
│   │   ├── context/       # React contexts
│   │   └── services/      # API services
│   └── package.json
├── package.json            # Root package.json for managing both
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register a new user
- `POST /api/auth/signin` - Login and get JWT token

### Todos
- `GET /api/todos` - Get all user's todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/{id}` - Update a todo
- `DELETE /api/todos/{id}` - Delete a todo

### Chat
- `POST /api/chat` - Public chat endpoint

## Environment Variables

### Backend
- `SECRET_KEY` - Secret key for JWT signing
- `DATABASE_URL` - Database connection string
- `JWT_SECRET_KEY` - JWT secret key
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time

### Frontend
- `NEXT_PUBLIC_BACKEND_URL` - Backend API URL for client-side requests
- `BACKEND_URL` - Backend API URL for server-side requests

## Security Features

- Passwords are securely hashed using bcrypt
- JWT tokens with configurable expiration
- Proper CORS configuration
- Input validation and sanitization
- Authentication required for protected routes

## Development

The application is designed with the following principles:

- **Type Safety**: Full TypeScript support on both frontend and backend
- **Security First**: Proper authentication and authorization
- **Responsive Design**: Works on all device sizes
- **Performance**: Optimized for speed and efficiency
- **Maintainable**: Clean, modular code structure

## Troubleshooting

If you encounter issues:

1. Make sure all environment variables are set correctly
2. Check that the backend is running before starting the frontend
3. Verify database connections and permissions
4. Check browser console and server logs for error messages

For support, please open an issue in the repository.
