import { useState } from "react";
import type { ChatMessage } from "../types";
import { askQuestion } from "../api/ask";

export function useChat() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [loading, setLoading] = useState(false);

  // function sends users qs to backend and updates chat with response
  const sendMessage = async (question: string) => {
    const trimmedQuestion = question.trim();

    // stop if empty q or another q processing to prevent errors and duplicates
    if (!trimmedQuestion || loading) return;

    const userMessage: ChatMessage = {
      id: Date.now(),
      role: "user",
      content: trimmedQuestion,
    };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await askQuestion(trimmedQuestion);

      // AI's response set and added to convo
      const assistantMessage: ChatMessage = {
        id: Date.now() + 1,
        role: "assistant",
        content: response.answer,
      };
      setMessages((prev) => [...prev, assistantMessage]);
    
      // catch API request failures, adds error to convo so user can see
    } catch (err) {
      const errorMessage = err instanceof Error ? 
        err.message : 
        "Something went wrong. Please try again.";

      const assistantMessage: ChatMessage = {
        id: Date.now() + 1,
        role: "assistant",
        content: `Error: ${errorMessage}`,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } finally {
      setLoading(false);
    }
  };

  return {
    messages,
    loading,
    sendMessage,
  };
}