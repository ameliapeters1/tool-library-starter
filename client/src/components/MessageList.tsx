import type { ChatMessage } from "../types";

interface MessageListProps {
  messages: ChatMessage[];
}

function MessageList({ messages }: MessageListProps) {
  return (
    <div>
      {messages.map((message) => (
        <p key={message.id}>
          <strong>
            {message.role === "user" ? "You: " : "Assistant: "}
          </strong>
          {message.content}
        </p>
      ))}
    </div>
  );
}

export default MessageList;
