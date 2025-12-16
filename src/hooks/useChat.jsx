import axios from "axios";
import { createContext, useContext, useEffect, useState } from "react";
import { useModelStore } from "../store/model.store";

const backendUrl = import.meta.env.VITE_API_URL || "https://api.avatar.sahilpatel.cloud/chat";

const ChatContext = createContext();

export async function chatapi(data) {
  return await axios.post(backendUrl, data);
}


export async function processLlmContent(content) {
  const thinkRegex = /<think>[\s\S]*?<\/think>/;
  const thinkMatch = content.match(thinkRegex);

  let thinking = "";
  let answer = content;

  if (thinkMatch) {
    thinking = thinkMatch[0]; // including the <think> tags
    // Remove the <think> block from the answer part and trim whitespace
    answer = content.replace(thinkRegex, "").trim();
  }

  return {
    thinking,
    answer,
  };
}


export const ChatProvider = ({ children }) => {
  const { gender } = useModelStore((state) => state)
  const chat = async (message) => {
    setLoading(true);
    const data = await chatapi({ message, gender })
    // const resp = await processLlmContent(data.data.response);
    // const x = await msgToAudio({ text: resp.answer })
    const res = data.data
    setMessages((messages) => [...messages, res]);
    setLoading(false);
  };
  const [messages, setMessages] = useState([]);
  const [message, setMessage] = useState();
  const [loading, setLoading] = useState(false);
  const [cameraZoomed, setCameraZoomed] = useState(true);
  const onMessagePlayed = () => {
    setMessages((messages) => messages.slice(1));
  };

  useEffect(() => {
    if (messages.length > 0) {
      setMessage(messages[0]);
    } else {
      setMessage(null);
    }
  }, [messages]);

  return (
    <ChatContext.Provider
      value={{
        chat,
        message,
        onMessagePlayed,
        loading,
        cameraZoomed,
        setCameraZoomed,
      }}
    >
      {children}
    </ChatContext.Provider>
  );
};

export const useChat = () => {
  const context = useContext(ChatContext);
  if (!context) {
    throw new Error("useChat must be used within a ChatProvider");
  }
  return context;
};
