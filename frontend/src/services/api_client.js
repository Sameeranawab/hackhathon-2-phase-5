/**
 * API Client for communicating with the backend
 */
class ApiClient {
  constructor(baseURL) {
    this.baseURL = baseURL;
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const defaultHeaders = {
      'Content-Type': 'application/json',
    };

    // Add auth token if available
    const authToken = localStorage.getItem('authToken');
    if (authToken) {
      defaultHeaders['Authorization'] = `Bearer ${authToken}`;
    }

    const config = {
      headers: { ...defaultHeaders, ...options.headers },
      ...options,
    };

    // Add body if present
    if (options.body && typeof options.body === 'object') {
      config.body = JSON.stringify(options.body);
    }

    try {
      const response = await fetch(url, config);
      
      // Handle different response statuses
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }
      
      // Return JSON data if response has content
      if (response.status !== 204) {
        return await response.json();
      }
      
      return {};
    } catch (error) {
      console.error(`API request failed: ${url}`, error);
      throw error;
    }
  }

  // Authentication methods
  async login(credentials) {
    return this.request('/auth/login', {
      method: 'POST',
      body: credentials,
    });
  }

  async register(userData) {
    return this.request('/auth/register', {
      method: 'POST',
      body: userData,
    });
  }

  // Task methods
  async getTasks(filters = {}) {
    const params = new URLSearchParams(filters);
    return this.request(`/tasks?${params}`);
  }

  async createTask(taskData) {
    return this.request('/tasks', {
      method: 'POST',
      body: taskData,
    });
  }

  async updateTask(taskId, taskData) {
    return this.request(`/tasks/${taskId}`, {
      method: 'PUT',
      body: taskData,
    });
  }

  async deleteTask(taskId) {
    return this.request(`/tasks/${taskId}`, {
      method: 'DELETE',
    });
  }

  async completeTask(taskId) {
    return this.request(`/tasks/${taskId}/complete`, {
      method: 'PATCH',
    });
  }

  // Chat methods
  async processChatMessage(message) {
    return this.request('/chat/process', {
      method: 'POST',
      body: { message },
    });
  }

  // Reminder methods
  async getUpcomingReminders() {
    return this.request('/reminders/upcoming');
  }

  async scheduleReminder(taskId) {
    return this.request('/reminders/schedule', {
      method: 'POST',
      body: { taskId },
    });
  }
}

// Create a singleton instance
const apiClient = new ApiClient(process.env.REACT_APP_API_URL || 'http://localhost:8000');

export default apiClient;