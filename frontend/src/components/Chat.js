
import React, { useState, useRef, useEffect } from "react";

export default function Chat({ model, domain }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const send = async () => {
    const query = input.trim();

    if (!query || loading) return;

    setInput("");
    setLoading(true);

    setMessages(prev => [
      ...prev,
      { role: "user", text: query },
      { role: "assistant", text: "", meta: "" }
    ]);

    try {
      const res = await fetch(
        "http://localhost:8000/api/chat/stream",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            query,
            model,
            domain
          })
        }
      );

      if (!res.ok) {
        throw new Error(await res.text());
      }

      const actualDomain = res.headers.get("X-Agent-Domain");
      const actualModel = res.headers.get("X-Agent-Model");

      const meta = `${actualDomain} • ${actualModel}`;

      const reader = res.body.getReader();
      const decoder = new TextDecoder();

      let answer = "";

      while (true) {
        const { value, done } = await reader.read();

        if (done) break;

        answer += decoder.decode(value, { stream: true });

        setMessages(prev => {
          const updated = [...prev];
          const last = updated.length - 1;

          updated[last] = {
            ...updated[last],
            text: answer,
            meta
          };

          return updated;
        });
      }

      answer += decoder.decode();

      setMessages(prev => {
        const updated = [...prev];
        const last = updated.length - 1;

        updated[last] = {
          ...updated[last],
          text: answer,
          meta
        };

        return updated;
      });

    } catch (error) {
      setMessages(prev => {
        const updated = [...prev];
        const last = updated.length - 1;

        updated[last] = {
          ...updated[last],
          text: `Something went wrong: ${error.message}`
        };

        return updated;
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="rounded-2xl border border-slate-800 bg-[#101827] shadow-2xl overflow-hidden">

      <div className="h-[480px] overflow-y-auto p-5 md:p-7 space-y-6">

        {messages.length === 0 && (
          <div className="h-full flex flex-col items-center justify-center text-center">

            <div className="h-16 w-16 rounded-2xl bg-blue-600/20 border border-blue-500/30 flex items-center justify-center text-3xl mb-5">
              ✦
            </div>

            <h3 className="text-xl font-semibold">
              What would you like to explore?
            </h3>

            <p className="text-sm text-slate-400 mt-2 max-w-md">
              Your AI agent can understand questions across multiple domains
              and automatically select the appropriate specialist.
            </p>

          </div>
        )}

        {messages.map((message, index) => (
          <div
            key={index}
            className={
              message.role === "user"
                ? "flex justify-end"
                : "flex justify-start"
            }
          >

            <div className={
              message.role === "user"
                ? "max-w-[90%] md:max-w-[80%] bg-blue-600 rounded-2xl rounded-br-sm px-5 py-3"
                : "max-w-[90%] md:max-w-[85%] bg-[#1a2639] border border-slate-700 rounded-2xl rounded-bl-sm px-5 py-4"
            }>

              <div className="text-sm leading-7 whitespace-pre-wrap break-words">
                {message.text}
                {message.role === "assistant" &&
                  loading &&
                  index === messages.length - 1 && (
                    <span className="text-blue-400 animate-pulse"> ▍</span>
                  )}
              </div>

              {message.meta && (
                <div className="mt-4 pt-3 border-t border-slate-700 text-xs text-blue-300">
                  ✦ {message.meta}
                </div>
              )}

            </div>

          </div>
        ))}

        <div ref={bottomRef} />

      </div>

      <div className="border-t border-slate-800 p-4 md:p-5">

        <div className="flex items-center gap-3 bg-[#0b1220] border border-slate-700 rounded-xl p-2 focus-within:border-blue-500 transition">

          <input
            className="flex-1 min-w-0 bg-transparent px-3 py-2 text-sm outline-none placeholder:text-slate-500"
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                send();
              }
            }}
            placeholder="Message your AI assistant..."
            disabled={loading}
          />

          <button
            onClick={send}
            disabled={loading || !input.trim()}
            className="bg-blue-600 hover:bg-blue-500 disabled:opacity-40 rounded-lg px-5 py-3 text-sm font-semibold transition"
          >
            {loading ? "Generating..." : "Send ↗"}
          </button>

        </div>

        <p className="text-center text-xs text-slate-600 mt-3">
          Powered by Qwen 2.5 7B running locally through Ollama
        </p>

      </div>

    </div>
  );
}
