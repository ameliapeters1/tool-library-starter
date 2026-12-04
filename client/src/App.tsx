import {useChat} from './hooks/useChat';
import MessageList from './components/MessageList';
import ChatForm from './components/ChatForm';

function App() {
  const {messages, sendMessage, loading} = useChat();

  const handleSubmit = (question: string) => {
    sendMessage(question);
  }

  return (
    <div className="page">
      <h1>Neighbourhood Tool Library</h1>
      <h2>Chat with me</h2>
      <p>Ask me questions about the tool library!</p>

      {loading && <p>I'm thinking...</p>}

      <MessageList messages={messages} />

      <ChatForm onSend={handleSubmit} />
    </div>
  );
}

export default App;
