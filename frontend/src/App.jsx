import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { isAuthenticated, removeAuthToken } from './utils/auth';
import LoginForm from './components/LoginForm';
import RegisterForm from './components/RegisterForm';
import TaskList from './components/TaskList';
import TaskForm from './components/TaskForm';
import './App.css'; // Import CSS file

function App() {
  const [currentUser, setCurrentUser] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  // Check if user is authenticated on app load
  useEffect(() => {
    // In a real app, you might want to validate the token with an API call
    if (isAuthenticated()) {
      // Here you would typically fetch user details from the API
      // For now, we'll just set a placeholder
      setCurrentUser({ id: 'placeholder-id', email: 'placeholder@example.com' });
    }
    setIsLoading(false);
  }, []);

  const handleLogin = (user) => {
    setCurrentUser(user);
  };

  const handleLogout = () => {
    removeAuthToken();
    setCurrentUser(null);
  };

  const handleRegister = (user) => {
    // After registration, you might want to automatically log in
    setCurrentUser(user);
  };

  if (isLoading) {
    return <div className="app-loading">Loading...</div>;
  }

  return (
    <Router>
      <div className="App">
        <header className="app-header">
          <h1>Todo App</h1>
          {currentUser && (
            <div className="user-info">
              <span>Welcome, {currentUser.email}</span>
              <button onClick={handleLogout} className="logout-btn">Logout</button>
            </div>
          )}
        </header>

        <main className="app-main">
          <Routes>
            <Route 
              path="/login" 
              element={
                currentUser ? 
                <Navigate to="/" /> : 
                <LoginForm onLoginSuccess={handleLogin} />
              } 
            />
            <Route 
              path="/register" 
              element={
                currentUser ? 
                <Navigate to="/" /> : 
                <RegisterForm onRegisterSuccess={handleRegister} />
              } 
            />
            <Route 
              path="/" 
              element={
                currentUser ? 
                <>
                  <TaskForm onTaskAdded={() => console.log('Task added')} />
                  <TaskList userId={currentUser.id} />
                </> : 
                <Navigate to="/login" />
              } 
            />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;