import React, { useState, useEffect } from 'react';
import './ChatInterface.css';

const ChatInterface = ({ apiUrl }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  // Sample initial messages
  useEffect(() => {
    setMessages([
      { id: 1, text: "Hello! I'm your AI task assistant. How can I help you today?", sender: 'bot' },
      { id: 2, text: "You can ask me to add tasks, show your tasks, or mark tasks as complete.", sender: 'bot' }
    ]);
  }, []);

  const sendMessage = async () => {
    if (!inputValue.trim()) return;

    // Add user message to chat
    const userMessage = {
      id: Date.now(),
      text: inputValue,
      sender: 'user'
    };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Call the backend API to process the message
      const response = await fetch(`${apiUrl}/chat/process`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: inputValue }),
      });

      if (response.ok) {
        const data = await response.json();
        const botMessage = {
          id: Date.now() + 1,
          text: data.response || "I processed your request.",
          sender: 'bot'
        };
        setMessages(prev => [...prev, botMessage]);
      } else {
        const errorMessage = {
          id: Date.now() + 1,
          text: "Sorry, I couldn't process that request. Please try again.",
          sender: 'bot'
        };
        setMessages(prev => [...prev, errorMessage]);
      }
    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessage = {
        id: Date.now() + 1,
        text: "Sorry, there was an error connecting to the server. Please try again.",
        sender: 'bot'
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
      <div className="chat-messages">
        {messages.map((message) => (
          <div
            key={message.id}
            className={`message ${message.sender === 'user' ? 'user-message' : 'bot-message'}`}
          >
            <div className="message-text">{message.text}</div>
            <div className="message-sender">{message.sender === 'user' ? 'You' : 'AI Assistant'}</div>
          </div>
        ))}
        {isLoading && (
          <div className="message bot-message">
            <div className="message-text">Thinking...</div>
            <div className="message-sender">AI Assistant</div>
          </div>
        )}
      </div>
      <div className="chat-input-area">
        <textarea
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message here (e.g., 'Add a task to buy groceries')"
          className="chat-input"
          rows="3"
        />
        <button onClick={sendMessage} disabled={isLoading} className="send-button">
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatInterface;