/**
 * Utility functions for managing conversation state and data
 */

export const ConversationUtils = {
  /**
   * Generate a conversation title based on the first message
   */
  generateConversationTitle(firstMessage, maxLength = 50) {
    if (!firstMessage) return 'New Conversation';

    // Take the first part of the message and truncate if needed
    const title = firstMessage.length > maxLength
      ? firstMessage.substring(0, maxLength) + '...'
      : firstMessage;

    return title.charAt(0).toUpperCase() + title.slice(1);
  },

  /**
   * Format a timestamp for display
   */
  formatTimestamp(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  },

  /**
   * Format a date for display
   */
  formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString();
  },

  /**
   * Group messages by date for display
   */
  groupMessagesByDate(messages) {
    const groups = {};

    messages.forEach(message => {
      const date = new Date(message.timestamp).toDateString();
      if (!groups[date]) {
        groups[date] = [];
      }
      groups[date].push(message);
    });

    return groups;
  },

  /**
   * Check if two messages should be grouped (same sender, close in time)
   */
  shouldGroupMessages(currentMsg, previousMsg, timeThresholdMs = 300000) { // 5 minutes
    if (!previousMsg) return false;

    const currentTime = new Date(currentMsg.timestamp).getTime();
    const prevTime = new Date(previousMsg.timestamp).getTime();

    return (
      currentMsg.sender === previousMsg.sender &&
      (currentTime - prevTime) < timeThresholdMs
    );
  },

  /**
   * Sanitize user input to prevent XSS
   */
  sanitizeInput(input) {
    if (typeof input !== 'string') return input;

    return input
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#x27;');
  },

  /**
   * Extract task-related keywords from a message
   */
  extractTaskKeywords(message) {
    const keywords = {
      action: null,
      priority: null,
      date: null,
      time: null
    };

    const lowerMsg = message.toLowerCase();

    // Extract action keywords
    if (lowerMsg.includes('add') || lowerMsg.includes('create') || lowerMsg.includes('make')) {
      keywords.action = 'create';
    } else if (lowerMsg.includes('list') || lowerMsg.includes('show') || lowerMsg.includes('view')) {
      keywords.action = 'list';
    } else if (lowerMsg.includes('complete') || lowerMsg.includes('done') || lowerMsg.includes('finish')) {
      keywords.action = 'complete';
    } else if (lowerMsg.includes('update') || lowerMsg.includes('change') || lowerMsg.includes('modify')) {
      keywords.action = 'update';
    } else if (lowerMsg.includes('delete') || lowerMsg.includes('remove')) {
      keywords.action = 'delete';
    }

    // Extract priority keywords
    if (lowerMsg.includes('high priority') || lowerMsg.includes('urgent') || lowerMsg.includes('asap')) {
      keywords.priority = 'high';
    } else if (lowerMsg.includes('low priority')) {
      keywords.priority = 'low';
    } else if (lowerMsg.includes('medium priority')) {
      keywords.priority = 'medium';
    }

    // Extract date keywords
    if (lowerMsg.includes('today')) {
      keywords.date = 'today';
    } else if (lowerMsg.includes('tomorrow')) {
      keywords.date = 'tomorrow';
    } else if (lowerMsg.includes('this week')) {
      keywords.date = 'this_week';
    } else if (lowerMsg.includes('next week')) {
      keywords.date = 'next_week';
    }

    return keywords;
  },

  /**
   * Validate user input
   */
  validateInput(input) {
    const errors = [];

    if (!input || input.trim().length === 0) {
      errors.push('Message cannot be empty');
    }

    if (input.length > 1000) {
      errors.push('Message is too long (max 1000 characters)');
    }

    return {
      isValid: errors.length === 0,
      errors
    };
  }
};