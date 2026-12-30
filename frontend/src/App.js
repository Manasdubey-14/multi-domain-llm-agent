
import React, { useState } from "react";
import Chat from "./components/Chat";

export default function App() {
  const [domain, setDomain] = useState("");

  const domains = [
    { id: "healthcare", name: "Healthcare", icon: "✚" },
    { id: "finance", name: "Finance", icon: "₹" },
    { id: "business", name: "Business", icon: "◈" },
    { id: "coding", name: "Coding", icon: "⌘" },
  ];

  return (
    <div className="min-h-screen bg-[#090d18] text-white flex">

      {/* Sidebar */}
      <aside className="hidden md:flex w-64 flex-col border-r border-slate-800 bg-[#0d1322] p-5">

        <div className="flex items-center gap-3 mb-10">
          <div className="h-10 w-10 rounded-xl bg-blue-600 flex items-center justify-center text-xl font-bold">
            AI
          </div>

          <div>
            <h1 className="font-bold text-sm">Multi-Domain</h1>
            <p className="text-xs text-slate-400">LLM Agent</p>
          </div>
        </div>

        <button
          onClick={() => window.location.reload()}
          className="w-full bg-blue-600 hover:bg-blue-500 rounded-xl py-3 text-sm font-semibold transition"
        >
          + New conversation
        </button>

        <div className="mt-9">
          <p className="text-xs uppercase tracking-widest text-slate-500 mb-4">
            AI Domains
          </p>

          <div className="space-y-2">
            {domains.map((item) => (
              <button
                key={item.id}
                onClick={() => setDomain(item.id)}
                className={`w-full flex items-center gap-3 px-3 py-3 rounded-lg text-sm transition ${
                  domain === item.id
                    ? "bg-blue-600/20 text-blue-400"
                    : "text-slate-400 hover:bg-slate-800 hover:text-white"
                }`}
              >
                <span>{item.icon}</span>
                {item.name}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-auto border-t border-slate-800 pt-5">
          <p className="text-xs text-slate-500">Powered by</p>
          <p className="text-sm font-semibold mt-1">Ollama + Qwen 2.5</p>
          <p className="text-xs text-green-400 mt-2">● Local model</p>
        </div>

      </aside>

      {/* Main workspace */}
      <main className="flex-1 min-w-0">

        <header className="h-16 border-b border-slate-800 flex items-center justify-between px-5 md:px-8">

          <div>
            <h2 className="font-semibold text-sm md:text-base">
              AI Workspace
            </h2>
            <p className="text-xs text-slate-500">
              Intelligent multi-domain assistant
            </p>
          </div>

          <div className="flex items-center gap-2 bg-slate-800/70 border border-slate-700 rounded-full px-3 py-2">
            <span className="h-2 w-2 rounded-full bg-green-400" />
            <span className="text-xs text-slate-300">
              Qwen 2.5 7B
            </span>
          </div>

        </header>

        <section className="max-w-5xl mx-auto px-4 md:px-8 py-8">

          <div className="mb-7">
            <h2 className="text-2xl md:text-3xl font-bold">
              Your AI assistant.
              <span className="text-blue-400"> One workspace.</span>
            </h2>

            <p className="text-slate-400 mt-2 text-sm">
              Ask questions across coding, finance, business and healthcare.
            </p>
          </div>

          <div className="mb-5 flex flex-wrap items-center gap-3">

            <label className="text-sm text-slate-400">
              Domain selection
            </label>

            <select
              value={domain}
              onChange={(e) => setDomain(e.target.value)}
              className="bg-[#141d30] border border-slate-700 rounded-xl px-4 py-2.5 text-sm outline-none focus:border-blue-500"
            >
              <option value="">Auto Route</option>
              {domains.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.name}
                </option>
              ))}
            </select>

            <span className="text-xs text-slate-500">
              {domain ? "Manual domain" : "Automatic classification"}
            </span>

          </div>

          <Chat model="gpt-4" domain={domain || null} />

          <p className="text-center text-xs text-slate-600 mt-5">
            AI can make mistakes. Verify important information independently.
          </p>

        </section>

      </main>

    </div>
  );
}
