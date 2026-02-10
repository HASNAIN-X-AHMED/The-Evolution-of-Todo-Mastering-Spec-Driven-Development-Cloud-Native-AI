/**
 * Utility functions for making authenticated API requests
 */

/**
 * Makes an authenticated API request
 * @param {string} endpoint - The API endpoint to call
 * @param {Object} options - Request options
 * @returns {Promise} - The response from the API
 */
export async function authenticatedRequest(endpoint, options = {}) {
  const token = localStorage.getItem('auth_token');
  
  const config = {
    headers: {
      'Content-Type': 'application/json',
      ...(token && { 'Authorization': `Bearer ${token}` }),
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(endpoint, config);

    // Handle 401 errors by redirecting to login
    if (response.status === 401) {
      localStorage.removeItem('auth_token');
      window.location.href = '/login';
      return;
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
    console.error('API request failed:', error);
    throw error;
  }
}

/**
 * Checks if the user is authenticated
 * @returns {boolean} - True if user is authenticated, false otherwise
 */
export function isAuthenticated() {
  const token = localStorage.getItem('auth_token');
  return !!token;
}

/**
 * Gets the current user's token
 * @returns {string|null} - The auth token or null if not authenticated
 */
export function getAuthToken() {
  return localStorage.getItem('auth_token');
}

/**
 * Removes the auth token from storage
 */
export function removeAuthToken() {
  localStorage.removeItem('auth_token');
}