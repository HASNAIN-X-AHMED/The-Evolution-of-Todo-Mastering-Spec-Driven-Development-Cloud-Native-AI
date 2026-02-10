import React from 'react';
import ChatInterface from './components/ChatInterface/ChatInterface';
import './App.css';

function App() {
  // For demo purposes, using a static user ID
  const userId = 'demo-user-12345';

  return (
    <div className="App">
      <header className="App-header">
        <h1>Todo AI Chatbot</h1>
      </header>
      <main>
        <ChatInterface userId={userId} />
      </main>
    </div>
  );
}

export default App;