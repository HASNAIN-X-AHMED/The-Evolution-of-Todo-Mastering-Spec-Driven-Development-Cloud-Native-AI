"use client";

import { useState, useRef, useEffect } from "react";

interface Message {
  id: string;
  content: string;
  sender: "user" | "assistant";
  timestamp: Date;
}

export default function ChatbotComponent() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      content: "Hello! I'm your AI assistant. How can I help you manage your tasks today?",
      sender: "assistant",
      timestamp: new Date(),
    },
  ]);
  const [inputValue, setInputValue] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<null | HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      content: inputValue,
      sender: "user",
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue("");
    setIsLoading(true);

    const safeJson = async (res: Response) => {
      const text = await res.text();
      try {
        // Attempt to parse as JSON first
        if (text.trim()) {
          const parsed = JSON.parse(text);
          
          // Check if the parsed object is empty or has no meaningful properties
          if (parsed && typeof parsed === 'object' && Object.keys(parsed).length === 0) {
            return { detail: "Server returned an empty response" };
          }
          
          return parsed;
        } else {
          // Return fallback message for empty response
          return { detail: "Server returned an empty response" };
        }
      } catch (e) {
        // If JSON parsing fails, return a safe object with the raw text
        // Check if it's a meaningful plain text error message
        if (text && text.trim()) {
          return { detail: text.trim() };
        } else {
          // Empty response
          return { detail: "Server returned an invalid response" };
        }
      }
    };

    try {
      // Call the Next.js API route which proxies to the backend
      const response = await fetch('/api/chat', {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: inputValue,
        }),
      });

      if (!response.ok) {
        // Even if response is not ok, try to get the response data
        const errorData = await response.text();
        let parsedError = { detail: "Unknown error occurred" };
        
        try {
          parsedError = JSON.parse(errorData);
        } catch (parseError) {
          // If parsing fails, use the raw text
          parsedError = { detail: errorData || "Unknown error occurred" };
        }

        // Check if the backend sent a reply despite the error status
        if (parsedError.reply) {
          const assistantMessage: Message = {
            id: Date.now().toString(),
            content: parsedError.reply,
            sender: "assistant",
            timestamp: new Date(),
          };
          setMessages((prev) => [...prev, assistantMessage]);
        } else {
          // If no reply, show the error detail
          const errorMessage: Message = {
            id: Date.now().toString(),
            content: parsedError.detail || "An error occurred processing your request",
            sender: "assistant",
            timestamp: new Date(),
          };
          setMessages((prev) => [...prev, errorMessage]);
        }
      } else {
        // Success case - response.ok is true
        const data = await safeJson(response);

        // Add assistant message - handle both reply (public endpoint) and response (authenticated endpoint)
        // Check if data is empty or has no meaningful content
        if (!data || typeof data === 'object' && Object.keys(data).length === 0) {
          const assistantMessage: Message = {
            id: Date.now().toString(),
            content: "Sorry, I couldn't process that. Server returned an empty response.",
            sender: "assistant",
            timestamp: new Date(),
          };
          setMessages((prev) => [...prev, assistantMessage]);
          return;
        }

        const assistantMessage: Message = {
          id: Date.now().toString(),
          content: data.response || data.reply || data.detail || "Sorry, I couldn't process that.",
          sender: "assistant",
          timestamp: new Date(),
        };

        setMessages((prev) => [...prev, assistantMessage]);
      }
    } catch (error: any) {
      // Safe logging that checks if error has meaningful content
      if (error && typeof error === 'object' && Object.keys(error).length > 0) {
        console.error('Backend Error:', error);
      } else {
        console.error('Backend Error: Server returned an invalid response');
      }

      const errorMessage: Message = {
        id: Date.now().toString(),
        content: `Error: ${error.message || "Server returned an invalid response"}`,
        sender: "assistant",
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full bg-white/10 backdrop-blur-md border border-white/20 rounded-2xl p-6 shadow-xl">
      <div className="flex-1 overflow-y-auto max-h-96 mb-4 space-y-4">
        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${
              message.sender === "user" ? "justify-end" : "justify-start"
            }`}
          >
            <div
              className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                message.sender === "user"
                  ? "bg-indigo-500 text-white rounded-br-none"
                  : "bg-gray-200 text-gray-800 rounded-bl-none"
              }`}
            >
              <p>{message.content}</p>
              <p
                className={`text-xs mt-1 ${
                  message.sender === "user" ? "text-indigo-200" : "text-gray-500"
                }`}
              >
                {message.timestamp.toLocaleTimeString([], {
                  hour: "2-digit",
                  minute: "2-digit",
                })}
              </p>
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="flex justify-start">
            <div className="max-w-xs lg:max-w-md px-4 py-2 rounded-lg bg-gray-200 text-gray-800 rounded-bl-none">
              <div className="flex space-x-2">
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-75"></div>
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-150"></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          id="chat-input"
          name="chat-input"
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Type your message..."
          className="flex-1 rounded-xl border border-white/30 bg-white/10 text-white placeholder:text-white/50 focus:outline-none focus:ring-2 focus:ring-indigo-400/50 py-3 px-4 backdrop-blur-sm transition-all focus:bg-white/20"
          disabled={isLoading}
        />
        <button
          type="submit"
          disabled={isLoading || !inputValue.trim()}
          className="px-4 py-3 rounded-xl bg-gradient-to-r from-indigo-500 to-purple-500 text-white font-medium transition-all hover:from-indigo-600 hover:to-purple-600 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Send
        </button>
      </form>
    </div>
  );
}