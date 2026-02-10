class ApiClient {
  constructor(baseURL) {
    this.baseURL = baseURL || process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000';
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    
    // Get token from localStorage
    const token = typeof window !== 'undefined' ? localStorage.getItem('auth_token') : null;
    
    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...(token && { 'Authorization': `Bearer ${token}` }),
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);

      // Handle 401 errors by redirecting to login
      if (response.status === 401) {
        if (typeof window !== 'undefined') {
          localStorage.removeItem('auth_token');
          // Use window.location to redirect to login page
          window.location.href = '/login';
        }
        throw new Error('Unauthorized: Please log in again');
      }

      // Safely parse response
      let data;
      try {
        const text = await response.text();
        data = text.trim() ? JSON.parse(text) : {};
      } catch (parseError) {
        // If JSON parsing fails, return text response
        const text = await response.text();
        data = { message: text || 'Response could not be parsed' };
      }

      if (!response.ok) {
        throw new Error(data.detail || data.message || `HTTP error! status: ${response.status}`);
      }

      return data;
    } catch (error) {
      console.error(`API request failed: ${endpoint}`, error);
      throw error;
    }
  }

  // Chat endpoints
  async sendMessage(userId, message, conversationId = null) {
    return this.request(`/api/${userId}/chat`, {
      method: 'POST',
      body: JSON.stringify({ message, conversation_id: conversationId }),
    });
  }

  // Task endpoints
  async getUserTasks(userId, filters = {}) {
    let queryString = '';
    if (filters.status) queryString += `status=${filters.status}&`;
    if (filters.priority) queryString += `priority=${filters.priority}&`;

    // Remove trailing &
    if (queryString.endsWith('&')) queryString = queryString.slice(0, -1);

    const query = queryString ? `?${queryString}` : '';

    return this.request(`/api/${userId}/tasks${query}`);
  }

  async createTask(userId, taskData) {
    return this.request(`/api/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  }

  async getTask(userId, taskId) {
    return this.request(`/api/${userId}/tasks/${taskId}`);
  }

  async updateTask(userId, taskId, taskData) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  }

  async deleteTask(userId, taskId) {
    return this.request(`/api/${userId}/tasks/${taskId}`, {
      method: 'DELETE',
    });
  }
}

// Create a singleton instance
const apiClient = new ApiClient();

export default apiClient;