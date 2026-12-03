import { useState } from "react";
import { askQuestion } from "../api/ask";
import { Message } from "../types";

export const useChat = () => {
    const [messages, setMessages] = useState<Message[]>([]);
    const [loading, setLoading] = useState(false);

    const ask = async (question: string) => {
    setMessages((currentMessages) => [
        ...currentMessages,
        { role: "user", content: question },
    ]);
    setLoading(true);

    try {
        const response = await askQuestion(question);
        setMessages((currentMessages) => [
        ...currentMessages,
        { role: "assistant", content: response.answer },
        ]);
    } catch (err: unknown) {
        const errorText =
        err instanceof Error ? err.message : "Something went wrong. Please try again.";
        setMessages((currentMessages) => [
        ...currentMessages,
        { role: "assistant", content: errorText },
        ]);
    } finally {
        setLoading(false);
    }
    };

  return { messages, loading, ask };
};