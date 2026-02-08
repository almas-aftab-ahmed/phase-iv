// Service to handle communication with the chat API
class ChatService {
  constructor(baseURL = '/api') {
    this.baseURL = baseURL;
  }

  /**
   * Send a message to the chat API
   * @param {string} message - The user's message
   * @param {string|null} conversationId - Optional conversation ID to continue a conversation
   * @returns {Promise<Object>} The API response
   */
  async sendMessage(message, conversationId = null) {
    try {
      const token = localStorage.getItem('access_token');
      
      if (!token) {
        throw new Error('No authentication token found');
      }

      const response = await fetch(`${this.baseURL}/chat/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          message: message,
          conversation_id: conversationId
        })
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('Error sending message to chat API:', error);
      throw error;
    }
  }

  /**
   * Get conversation history (if needed)
   * @param {string} conversationId - The conversation ID
   * @returns {Promise<Object>} The API response with conversation history
   */
  async getConversationHistory(conversationId) {
    try {
      const token = localStorage.getItem('access_token');
      
      if (!token) {
        throw new Error('No authentication token found');
      }

      const response = await fetch(`${this.baseURL}/chat/history/${conversationId}`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('Error getting conversation history:', error);
      throw error;
    }
  }
}

// Export a singleton instance
const chatService = new ChatService();
export default chatService;