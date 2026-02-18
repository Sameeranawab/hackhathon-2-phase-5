import React, { useState, useEffect } from 'react';
import ChatInterface from '../components/ChatInterface';
import TaskList from '../components/TaskList';
import './Home.css';

const Home = () => {
  const [authToken, setAuthToken] = useState(localStorage.getItem('authToken'));
  const [isLoggedIn, setIsLoggedIn] = useState(!!authToken);
  const [showTaskList, setShowTaskList] = useState(false);

  const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  const handleLogin = (token) => {
    localStorage.setItem('authToken', token);
    setAuthToken(token);
    setIsLoggedIn(true);
  };

  const handleLogout = () => {
    localStorage.removeItem('authToken');
    setAuthToken(null);
    setIsLoggedIn(false);
  };

  return (
    <div className="home-page">
      <header className="header">
        <h1>AI-Powered Task Manager</h1>
        {isLoggedIn ? (
          <div className="user-controls">
            <button onClick={() => setShowTaskList(!showTaskList)}>
              {showTaskList ? 'Hide Tasks' : 'Show Tasks'}
            </button>
            <button onClick={handleLogout}>Logout</button>
          </div>
        ) : (
          <div className="auth-prompt">
            <p>Please log in to access your tasks</p>
          </div>
        )}
      </header>

      <main className="main-content">
        <div className="chat-section">
          <h2>Chat with Your AI Assistant</h2>
          <ChatInterface apiUrl={apiUrl} />
        </div>

        {isLoggedIn && showTaskList && (
          <div className="task-section">
            <TaskList apiUrl={apiUrl} authToken={authToken} />
          </div>
        )}
      </main>

      <footer className="footer">
        <p>AI-Powered Task Manager &copy; {new Date().getFullYear()}</p>
      </footer>
    </div>
  );
};

export default Home;