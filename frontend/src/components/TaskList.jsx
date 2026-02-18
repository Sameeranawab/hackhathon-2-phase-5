import React, { useState, useEffect } from 'react';
import './TaskList.css';

const TaskList = ({ apiUrl, authToken }) => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const response = await fetch(`${apiUrl}/tasks`, {
        headers: {
          'Authorization': `Bearer ${authToken}`,
          'Content-Type': 'application/json',
        },
      });

      if (response.ok) {
        const data = await response.json();
        setTasks(data);
      } else {
        setError('Failed to fetch tasks');
      }
    } catch (err) {
      setError('Error fetching tasks: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const markTaskComplete = async (taskId) => {
    try {
      const response = await fetch(`${apiUrl}/tasks/${taskId}/complete`, {
        method: 'PATCH',
        headers: {
          'Authorization': `Bearer ${authToken}`,
          'Content-Type': 'application/json',
        },
      });

      if (response.ok) {
        // Update the task status in the UI
        setTasks(tasks.map(task => 
          task.id === taskId ? { ...task, status: 'completed' } : task
        ));
      } else {
        alert('Failed to mark task as complete');
      }
    } catch (err) {
      alert('Error marking task as complete: ' + err.message);
    }
  };

  if (loading) return <div>Loading tasks...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <div className="task-list">
      <h2>Your Tasks</h2>
      {tasks.length === 0 ? (
        <p>No tasks found. Add some tasks using the chat!</p>
      ) : (
        <ul>
          {tasks.map(task => (
            <li key={task.id} className={`task-item ${task.status}`}>
              <div className="task-content">
                <h3>{task.title}</h3>
                <p>{task.description}</p>
                {task.dueDate && (
                  <p className="due-date">Due: {new Date(task.dueDate).toLocaleString()}</p>
                )}
                <p className="status">Status: {task.status}</p>
              </div>
              <div className="task-actions">
                {task.status !== 'completed' && (
                  <button 
                    onClick={() => markTaskComplete(task.id)}
                    className="complete-button"
                  >
                    Mark Complete
                  </button>
                )}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default TaskList;