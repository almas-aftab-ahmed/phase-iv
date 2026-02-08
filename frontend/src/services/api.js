// Base API URL - can be configured via environment variable
const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';

// Default headers for API requests
const getDefaultHeaders = () => ({
  'Content-Type': 'application/json',
});

// Helper function to get auth header if token exists
const getAuthHeader = () => {
  const token = localStorage.getItem('access_token');
  if (token) {
    return { Authorization: `Bearer ${token}` };
  }
  return {};
};

// Generic API request function
const apiRequest = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;
  const headers = {
    ...getDefaultHeaders(),
    ...getAuthHeader(),
    ...options.headers,
  };

  const config = {
    headers,
    ...options,
  };

  try {
    const response = await fetch(url, config);
    
    // Handle different response statuses
    if (!response.ok) {
      if (response.status === 401) {
        // Clear token if unauthorized
        localStorage.removeItem('access_token');
        window.location.href = '/login';
      }
      
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    
    // For successful responses, try to parse JSON
    if (response.status !== 204) { // No content
      return await response.json();
    }
    
    return null;
  } catch (error) {
    console.error(`API request error for ${url}:`, error);
    throw error;
  }
};

// Authentication API functions
export const authAPI = {
  register: (userData) => apiRequest('/auth/register', {
    method: 'POST',
    body: JSON.stringify(userData),
  }),
  
  login: (credentials) => apiRequest('/auth/login', {
    method: 'POST',
    body: JSON.stringify(credentials),
  }),
  
  getProfile: () => apiRequest('/auth/me'),
};

// Tasks API functions
export const tasksAPI = {
  getAll: (status = null, limit = 20, offset = 0) => {
    const params = new URLSearchParams({ limit, offset });
    if (status) params.append('status', status);
    return apiRequest(`/tasks?${params.toString()}`);
  },
  
  create: (taskData) => apiRequest('/tasks', {
    method: 'POST',
    body: JSON.stringify(taskData),
  }),
  
  getById: (taskId) => apiRequest(`/tasks/${taskId}`),
  
  update: (taskId, taskData) => apiRequest(`/tasks/${taskId}`, {
    method: 'PUT',
    body: JSON.stringify(taskData),
  }),
  
  delete: (taskId) => apiRequest(`/tasks/${taskId}`, {
    method: 'DELETE',
  }),
  
  toggleComplete: (taskId, completed) => apiRequest(`/tasks/${taskId}/complete?completed=${completed}`, {
    method: 'PATCH',
  }),
};

export default {
  authAPI,
  tasksAPI,
};