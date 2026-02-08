# Todo App Full-Stack

A full-stack todo application with user authentication, CRUD operations for tasks, and a responsive UI. The backend uses Python FastAPI with SQLModel and Neon PostgreSQL, while the frontend is built with React.

## Features

- User registration and login with secure authentication
- CRUD operations for todo tasks (add, update, delete, complete, list)
- Responsive UI that works on desktop and mobile devices
- Secure data storage with user isolation
- Clean, modular architecture ready for future enhancements

## Tech Stack

### Backend
- **Framework**: FastAPI
- **ORM**: SQLModel
- **Database**: PostgreSQL (Neon)
- **Authentication**: JWT tokens with bcrypt password hashing
- **Testing**: pytest

### Frontend
- **Framework**: React
- **Routing**: React Router
- **State Management**: React hooks
- **Styling**: CSS modules

## Project Structure

```
backend/
├── src/
│   ├── models/
│   │   ├── user.py
│   │   └── task.py
│   ├── services/
│   │   ├── auth_service.py
│   │   └── task_service.py
│   ├── api/
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── database/
│   │   └── database.py
│   ├── config/
│   │   └── settings.py
│   └── main.py
├── tests/
├── requirements.txt
└── .env

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   ├── services/
│   ├── utils/
│   ├── App.jsx
│   └── index.js
├── public/
├── package.json
└── tests/
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. Run the application:
   ```bash
   npm start
   ```

## API Documentation

Once the backend is running, you can access the automatically generated API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Testing

### Backend Tests

Run backend tests with pytest:
```bash
cd backend
pytest
```

### Frontend Tests

Run frontend tests:
```bash
cd frontend
npm test
```

## Future Enhancements (Phase 3)

- Integration with AI chatbot for task management
- Advanced filtering and search capabilities
- Task categorization and tagging
- Email notifications
- Calendar integration