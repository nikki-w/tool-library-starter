import { ChatForm } from "./components/ChatForm";
import { MessageList } from "./components/MessageList";
import { useChat } from "./hooks/useChat";

function App() {
  const { messages, loading, ask } = useChat();
  
  return (
    <div className="library-app">
      <header className="library-header">
        <h1>Neighbourhood Tool Library</h1>
        <p>
          Welcome to the Neighbourhood Tool Library! 
          Please send any requests or questions regarding the library to our assistant.
        </p>
      </header>
  
      <MessageList messages={ messages } loading={ loading }/>
      <ChatForm onSend={ask} loading={loading} />
    </div>
  );
}

export default App;
