import { FormEvent, useState } from "react";

interface ChatFormProps {
  onSend: (question: string) => void;
  loading: boolean;
}

export const ChatForm = ({ onSend, loading }: ChatFormProps) => {
  const [text, setText] = useState("");

  const handleSubmit = (event: FormEvent) => {
    event.preventDefault();
    if (!text.trim() || loading) return;
    onSend(text);
    setText("");
  };

  return (
    <form className="chat-form" onSubmit={handleSubmit}>
      <label htmlFor="question-input" className="input-label">
        Ask Shedward:
      </label>
      <input
        id="question-input"
        className="question-input"
        type="text"
        value={text}
        onChange={(event) => setText(event.target.value)}
        placeholder="e.g. Can I borrow a drill?"
        disabled={loading}
      />
      <button className="send-button" type="submit" disabled={loading || !text.trim()}>
        Ask Shedward
      </button>
    </form>
  );
};
