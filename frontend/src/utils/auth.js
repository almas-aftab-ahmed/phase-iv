// Utility functions for authentication

// Store the access token in localStorage
export const setAuthToken = (token) => {
  localStorage.setItem('access_token', token);
};

// Get the access token from localStorage
export const getAuthToken = () => {
  return localStorage.getItem('access_token');
};

// Remove the access token from localStorage
export const removeAuthToken = () => {
  localStorage.removeItem('access_token');
};

// Check if user is authenticated
export const isAuthenticated = () => {
  const token = getAuthToken();
  return !!token;
};

// Decode JWT token to get user info (if needed)
export const decodeToken = (token) => {
  if (!token) return null;
  
  try {
    // Remove 'Bearer ' prefix if present
    const cleanToken = token.startsWith('Bearer ') ? token.slice(7) : token;
    
    // Split token into parts
    const parts = cleanToken.split('.');
    if (parts.length !== 3) {
      throw new Error('Invalid token format');
    }
    
    // Decode the payload (second part)
    const payload = parts[1];
    // Add padding if needed
    const paddedPayload = payload.padEnd(payload.length + (4 - (payload.length % 4)) % 4, '=');
    
    const decodedPayload = atob(paddedPayload);
    return JSON.parse(decodedPayload);
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
};

// Get user info from token
export const getUserInfo = () => {
  const token = getAuthToken();
  if (!token) return null;
  
  const decoded = decodeToken(token);
  return decoded;
};