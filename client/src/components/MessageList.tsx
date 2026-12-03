import { Message } from "../types";

interface MessageListProps {
  messages: Message[];
  loading: boolean;
}

export const MessageList = ({ messages, loading }: MessageListProps) => {
  return (
    <section className="message-list" aria-label="Chat messages">
      {messages.length === 0 && (
        <p className="empty-text">
          Welcome to the Neighbourhood Tool Library! Ask Shedward about available tools or loan periods.
        </p>
      )}

      {messages.map((message, index) => {
        const isUser = message.role === "user";

        return (
          <div
            key={index}
            className={`message-row ${isUser ? "user-message" : "shedward-message"}`}
          >
            <span className="avatar" aria-hidden="true">
              {isUser ? "👷" : "🛠️"}
            </span>

            <div className="message-bubble">
              <strong>{isUser ? "You" : "Shedward"}</strong>
              <p>{message.content}</p>
            </div>
          </div>
        );
      })}

      {loading && <p className="loading-text">🛠️ Shedward is checking the shelves...</p>}
    </section>
  );
};

