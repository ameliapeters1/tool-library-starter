import { useState } from "react";

interface ChatFormProps {
  onSend: (question: string) => void;
}

function ChatForm({ onSend }: ChatFormProps) {
  const [question, setQuestion] = useState("");

  const handleSubmit = (event: React.SubmitEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (!question.trim()) {
      return;
    }

    onSend(question);
    setQuestion("");
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        placeholder="Ask a question..."
      />

      <button type="submit" disabled={!question.trim()}>
        Send
      </button>
    </form>
  );
}

export default ChatForm;