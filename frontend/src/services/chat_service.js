import apiClient from './api_client';

class ChatService {
  constructor(apiClient) {
    this.apiClient = apiClient;
  }

  async processUserMessage(userId, message, conversationId = null) {
    try {
      const response = await this.apiClient.sendMessage(userId, message, conversationId);
      return response;
    } catch (error) {
      console.error('Error processing user message:', error);
      throw error;
    }
  }

  async getConversationHistory(userId, conversationId) {
    try {
      // In our current implementation, conversation history is part of the chat endpoint
      // We'll need to enhance the backend to support this feature separately
      return [];
    } catch (error) {
      console.error('Error retrieving conversation history:', error);
      throw error;
    }
  }

  async createNewConversation(userId, initialMessage) {
    try {
      const response = await this.apiClient.sendMessage(userId, initialMessage, null);
      return response;
    } catch (error) {
      console.error('Error creating new conversation:', error);
      throw error;
    }
  }

  async saveConversationLocally(conversationId, messages) {
    try {
      const conversationData = {
        messages,
        updatedAt: new Date().toISOString()
      };
      localStorage.setItem(`conversation_${conversationId}`, JSON.stringify(conversationData));
    } catch (error) {
      console.error('Error saving conversation locally:', error);
      throw error;
    }
  }

  async loadConversationLocally(conversationId) {
    try {
      const stored = localStorage.getItem(`conversation_${conversationId}`);
      return stored ? JSON.parse(stored) : null;
    } catch (error) {
      console.error('Error loading conversation locally:', error);
      return null;
    }
  }
}

// Create a singleton instance
const chatService = new ChatService(apiClient);

export default chatService;