import React, { useState, useEffect } from 'react';
import './ChatInterface.css';

const ChatInterface = ({ userId }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState(null);

  // Load conversation from localStorage or start new one
  useEffect(() => {
    const savedConversation = localStorage.getItem(`conversation_${userId}`);
    if (savedConversation) {
      setConversationId(savedConversation);
    }
  }, [userId]);

  const sendMessage = async () => {
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      content: inputValue,
      sender: 'user',
      timestamp: new Date().toISOString()
    };

    // Add user message to UI immediately
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Call backend API
      const response = await fetch(`/api/${userId}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: inputValue,
          conversation_id: conversationId
        })
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // Update conversation ID if it's new
      if (data.conversation_id && !conversationId) {
        setConversationId(data.conversation_id);
        localStorage.setItem(`conversation_${userId}`, data.conversation_id);
      }

      // Add assistant response
      const assistantMessage = {
        id: Date.now() + 1,
        content: data.response,
        sender: 'assistant',
        timestamp: new Date().toISOString(),
        taskResult: data.task_operation_result
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);

      const errorMessage = {
        id: Date.now() + 1,
        content: 'Sorry, I encountered an error processing your request. Please try again.',
        sender: 'assistant',
        timestamp: new Date().toISOString(),
        isError: true
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <h2>Todo AI Assistant</h2>
        {conversationId && (
          <span className="conversation-id">Session: {conversationId.substring(0, 8)}...</span>
        )}
      </div>

      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="welcome-message">
            <p>Hello! I'm your AI assistant for managing tasks. You can:</p>
            <ul>
              <li>Add tasks: "Add groceries to buy"</li>
              <li>View tasks: "What do I need to do today?"</li>
              <li>Complete tasks: "Mark homework as done"</li>
            </ul>
          </div>
        ) : (
          messages.map((msg) => (
            <div
              key={msg.id}
              className={`message ${msg.sender} ${msg.isError ? 'error' : ''}`}
            >
              <div className="message-content">
                <p>{msg.content}</p>
                {msg.taskResult && msg.taskResult.operation !== 'none' && (
                  <div className="task-result">
                    <small>
                      Task operation: {msg.taskResult.operation} - {msg.taskResult.message}
                    </small>
                  </div>
                )}
              </div>
              <div className="message-timestamp">
                {new Date(msg.timestamp).toLocaleTimeString()}
              </div>
            </div>
          ))
        )}

        {isLoading && (
          <div className="message assistant">
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="chat-input-area">
        <textarea
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message here... (e.g., 'Add meeting with John tomorrow')"
          disabled={isLoading}
          rows="3"
        />
        <button onClick={sendMessage} disabled={!inputValue.trim() || isLoading}>
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatInterface;