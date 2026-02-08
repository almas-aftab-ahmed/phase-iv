import React from 'react';

const TaskItem = ({ task, onToggle, onDelete }) => {
  const getStatusClass = (status) => {
    switch (status) {
      case 'completed':
        return 'task-completed';
      case 'in_progress':
        return 'task-in-progress';
      case 'pending':
      default:
        return 'task-pending';
    }
  };

  const getPriorityClass = (priority) => {
    switch (priority) {
      case 'high':
      case 'urgent':
        return 'priority-high';
      case 'medium':
        return 'priority-medium';
      case 'low':
      default:
        return 'priority-low';
    }
  };

  return (
    <li className={`task-item ${getStatusClass(task.status)} ${getPriorityClass(task.priority)}`}>
      <div className="task-header">
        <input
          type="checkbox"
          checked={task.status === 'completed'}
          onChange={onToggle}
          className="task-checkbox"
        />
        <h3 className="task-title">{task.title}</h3>
        <button onClick={onDelete} className="delete-btn">Delete</button>
      </div>
      {task.description && (
        <p className="task-description">{task.description}</p>
      )}
      <div className="task-meta">
        <span className="task-status">Status: {task.status}</span>
        <span className="task-priority">Priority: {task.priority}</span>
        {task.due_date && (
          <span className="task-due">Due: {new Date(task.due_date).toLocaleDateString()}</span>
        )}
        <span className="task-created">Created: {new Date(task.created_at).toLocaleDateString()}</span>
      </div>
    </li>
  );
};

export default TaskItem;