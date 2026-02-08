# Quickstart Guide: Todo App Full-Stack

**Feature**: Todo App Full-Stack
**Date**: 2026-02-08
**Author**: Assistant

## Overview

This guide provides instructions for setting up and running the Todo App Full-Stack application locally. It covers both the backend (FastAPI) and frontend (React) components.

## Prerequisites

Before getting started, ensure you have the following installed:

- **Backend**:
  - Python 3.11+
  - pip (Python package manager)
  - PostgreSQL (or access to Neon PostgreSQL)

- **Frontend**:
  - Node.js 18+ (LTS recommended)
  - npm or yarn package manager

- **General**:
  - Git
  - A code editor (VS Code recommended)

## Backend Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Navigate to Backend Directory

```bash
cd backend
```

### 3. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Set Up Environment Variables

Create a `.env` file in the backend directory with the following content:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app_dev
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
NEON_DATABASE_URL=your-neon-db-url-here
```

### 6. Run Database Migrations

```bash
alembic upgrade head
```

### 7. Start the Backend Server

```bash
uvicorn src.main:app --reload --port 8000
```

The backend API will be available at `http://localhost:8000`.

## Frontend Setup

### 1. Navigate to Frontend Directory

```bash
cd frontend  # From the project root
```

### 2. Install Dependencies

```bash
npm install
```

Or if using yarn:

```bash
yarn install
```

### 3. Set Up Environment Variables

Create a `.env` file in the frontend directory with the following content:

```env
REACT_APP_API_BASE_URL=http://localhost:8000
REACT_APP_AUTH_DOMAIN=your-auth-domain
```

### 4. Start the Frontend Development Server

```bash
npm start
```

Or if using yarn:

```bash
yarn start
```

The frontend will be available at `http://localhost:3000`.

## Running Both Servers Together

For development, you can run both servers simultaneously using a process manager like `concurrently`:

```bash
# From the project root
npm install -g concurrently
concurrently "cd backend && uvicorn src.main:app --reload" "cd frontend && npm start"
```

## API Documentation

Once the backend is running, you can access the automatically generated API documentation at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Testing

### Backend Tests

```bash
# From the backend directory
pytest
```

### Frontend Tests

```bash
# From the frontend directory
npm test
```

## Building for Production

### Backend

The backend is ready for deployment as-is. Ensure your production environment variables are set correctly.

### Frontend

```bash
# From the frontend directory
npm run build
```

This creates an optimized build in the `build/` directory.

## Common Issues

### CORS Errors

If you encounter CORS errors during development, ensure the backend's CORS middleware is configured to allow requests from `http://localhost:3000`.

### Database Connection Issues

- Verify your PostgreSQL server is running
- Check that your database URL is correct in the environment variables
- Ensure the database exists and the user has appropriate permissions

### Authentication Issues

- Make sure Better Auth is properly configured
- Verify that the secret keys match between frontend and backend

## Next Steps

1. Review the [data model](data-model.md) to understand the database schema
2. Examine the [API contracts](contracts/) for detailed endpoint specifications
3. Check the [research document](research.md) for technology decisions and patterns
4. Look at the [implementation plan](plan.md) for the overall architecture