/**
 * Authentication Client for handling user authentication
 */
import apiClient from './api_client';

class AuthClient {
  constructor() {
    this.isAuthenticated = false;
    this.token = localStorage.getItem('authToken');
    if (this.token) {
      this.isAuthenticated = true;
    }
  }

  async login(credentials) {
    try {
      const response = await apiClient.login(credentials);
      this.setToken(response.access_token);
      this.isAuthenticated = true;
      return response;
    } catch (error) {
      console.error('Login failed:', error);
      throw error;
    }
  }

  async register(userData) {
    try {
      const response = await apiClient.register(userData);
      this.setToken(response.access_token);
      this.isAuthenticated = true;
      return response;
    } catch (error) {
      console.error('Registration failed:', error);
      throw error;
    }
  }

  logout() {
    this.removeToken();
    this.isAuthenticated = false;
  }

  setToken(token) {
    this.token = token;
    this.isAuthenticated = true;
    localStorage.setItem('authToken', token);
  }

  removeToken() {
    this.token = null;
    this.isAuthenticated = false;
    localStorage.removeItem('authToken');
  }

  getToken() {
    return this.token;
  }

  getAuthHeaders() {
    if (this.token) {
      return {
        'Authorization': `Bearer ${this.token}`
      };
    }
    return {};
  }

  async isAuthenticatedAsync() {
    // In a real implementation, you would verify the token with the backend
    // For now, just check if we have a token
    return !!this.token;
  }

  async enable2FA() {
    try {
      // This would call the backend to enable 2FA for the user
      const response = await apiClient.request('/auth/enable-2fa', {
        method: 'POST',
      });
      return response;
    } catch (error) {
      console.error('Failed to enable 2FA:', error);
      throw error;
    }
  }

  async verify2FA(token) {
    try {
      // This would call the backend to verify the 2FA token
      const response = await apiClient.request('/auth/verify-2fa', {
        method: 'POST',
        body: { token },
      });
      return response;
    } catch (error) {
      console.error('Failed to verify 2FA:', error);
      throw error;
    }
  }
}

// Create a singleton instance
const authClient = new AuthClient();

export default authClient;