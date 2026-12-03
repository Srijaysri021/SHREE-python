import React, { useEffect, useRef, useState } from "react";
import { createRoot } from "react-dom/client";
import { AudioLines, BookOpen, FileText, Layers3, ListChecks, LoaderCircle, MessageSquareText, Plus, Send, Sparkles, UploadCloud, X } from "lucide-react";
import { MAX_CONTEXT, MAX_QUESTION } from "../limits.js";
import { readDocument } from "./documents.js";
import "./style.css";

const suggestions = [
  { icon: BookOpen, title: "Summarize", question: "Summarize the main ideas in the documents." },
  { icon: ListChecks, title: "Key points", question: "What are the most important points in the documents?" },
  { icon: Layers3, title: "Explain simply", question: "Explain the main topic in simple terms." },
];

function App() {
  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [error, setError] = useState("");
  const [loadingFiles, setLoadingFiles] = useState(false);
  const [waiting, setWaiting] = useState(false);
  const [dragging, setDragging] = useState(false);
  const fileInput = useRef(null);
  const logEnd = useRef(null);
  const busy = loadingFiles || waiting;

  useEffect(() => {
    if (messages.length) logEnd.current?.scrollIntoView({ block: "nearest" });
  }, [messages, waiting]);

  async function addFiles(files) {
    if (busy || !files.length) return;
    setLoadingFiles(true);
    setError("");
    const next = [...documents];
    const errors = [];
    let length = next.map((document) => document.text).join("\n\n").length;
    for (const file of files) {
      if (next.length >= 8) {
        errors.push("Add up to 8 documents per workspace.");
        break;
      }
      try {
        const document = await readDocument(file);
        const addedLength = document.text.length + (next.length ? 2 : 0);
        if (length + addedLength > MAX_CONTEXT) {
          throw new Error(`${file.name} exceeds the workspace text limit. Try a smaller selection.`);
        }
        next.push(document);
        length += addedLength;
      } catch (problem) {
        errors.push(problem.message || `Could not read ${file.name}.`);
      }
    }
    setDocuments(next);
    setError(errors.join(" "));
    setLoadingFiles(false);
  }

  async function ask(value) {
    const prompt = value.trim();
    if (busy || !documents.length || !prompt) return;
    setWaiting(true);
    setError("");
    setQuestion("");
    setMessages((previous) => [...previous, { role: "user", text: prompt }]);
    try {
      const response = await fetch("/api/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: prompt, context: documents.map((document) => document.text).join("\n\n") }),
      });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error);
      setMessages((previous) => [...previous, { role: "assistant", text: result.answer }]);
    } catch (problem) {
      setError(problem.message || "The question could not be sent.");
      setQuestion(prompt);
      setMessages((previous) => previous.slice(0, -1));
    } finally {
      setWaiting(false);
    }
  }

  return (
    <div className="shell">
      <header className="topbar">
        <div className="brand"><span className="brand-mark"><AudioLines size={23} /></span>JARVIS</div>
        <span className="top-divider" />
        <span className="workspace-label">Document Workspace</span>
      </header>

      <main className="layout">
        <aside className="panel library" aria-labelledby="library-title">
          <div className="panel-top">
            <span className="small-mark"><FileText size={19} /></span>
            <div><h2 id="library-title">Documents</h2><p>{documents.length ? `${documents.length} added` : "Add files to get started"}</p></div>
            {documents.length > 0 && <button className="icon-button add" type="button" aria-label="Add files" disabled={busy} onClick={() => fileInput.current.click()}><Plus size={19} /></button>}
          </div>
          <input type="file" ref={fileInput} hidden multiple accept=".pdf,.txt,.md"
            onChange={(event) => { addFiles(Array.from(event.target.files)); event.target.value = ""; }} />
          <div className={`dropzone ${dragging ? "dragging" : ""}`}
            onDragOver={(event) => { event.preventDefault(); if (!busy) setDragging(true); }}
            onDragLeave={(event) => { if (!event.currentTarget.contains(event.relatedTarget)) setDragging(false); }}
            onDrop={(event) => { event.preventDefault(); setDragging(false); addFiles(Array.from(event.dataTransfer.files)); }}>
            <span className="upload-mark">{loadingFiles ? <LoaderCircle className="spin" size={23} /> : <UploadCloud size={23} />}</span>
            <strong>{loadingFiles ? "Reading documents" : "Drop your files here"}</strong>
            <span>PDF, TXT, MD · 20 MB each</span>
            <button className="secondary" type="button" disabled={busy} onClick={() => fileInput.current.click()}>Browse files</button>
          </div>
          {documents.length > 0 && (
            <ul className="files">
              {documents.map((document) => (
                <li key={document.id}>
                  <FileText size={17} className="file-icon" />
                  <span className="file-info"><strong title={document.name}>{document.name}</strong>
                    <small>{document.extension.toUpperCase()}{document.pageCount ? ` · ${document.pageCount} pages` : ""}</small></span>
                  <button className="icon-button" type="button" aria-label={`Remove ${document.name}`} disabled={busy}
                    onClick={() => setDocuments((previous) => previous.filter(({ id }) => id !== document.id))}><X size={17} /></button>
                </li>
              ))}
            </ul>
          )}
          <p className="privacy">Files are read in your browser. Document text is sent to Gemini when you ask a question.</p>
        </aside>

        <section className="panel chat" aria-labelledby="chat-title">
          <div className="panel-top chat-heading">
            <span className="small-mark"><MessageSquareText size={19} /></span>
            <div><h2 id="chat-title">Document chat</h2><p>Answers grounded in your files</p></div>
            {messages.length > 0 && <button className="secondary clear" type="button" disabled={busy} onClick={() => { setMessages([]); setError(""); }}>Clear chat</button>}
          </div>
          <div className="chat-body" role="log" aria-label="Conversation">
            {!messages.length ? (
              <div className="welcome">
                <div className="hero-icon"><Sparkles size={35} strokeWidth={1.5} /></div>
                <h1>Ask your documents<span>.</span></h1>
                <p>Upload a PDF or text file, then ask JARVIS to find what matters.</p>
                <div className="suggestions">
                  {suggestions.map(({ icon: Icon, title, question: sample }) => (
                    <button type="button" key={title} disabled={busy || !documents.length} onClick={() => ask(sample)}><Icon size={16} />{title}</button>
                  ))}
                </div>
              </div>
            ) : (
              <div className="conversation">
                {messages.map(({ role, text }, index) => (
                  <article className={`message ${role}`} key={index}>
                    <strong>{role === "assistant" ? "JARVIS" : "You"}</strong>
                    <p>{text}</p>
                  </article>
                ))}
                {waiting && <p className="thinking"><LoaderCircle size={16} className="spin" /> Reading your documents…</p>}
                <div ref={logEnd} />
              </div>
            )}
          </div>
          <div className="composer-wrap">
            {error && <p className="error" role="alert">{error}</p>}
            <form className="composer" onSubmit={(event) => { event.preventDefault(); ask(question); }}>
              <input aria-label="Question" placeholder={documents.length ? "Ask a question about your documents…" : "Add documents to ask a question…"}
                value={question} maxLength={MAX_QUESTION} disabled={!documents.length || busy} onChange={(event) => setQuestion(event.target.value)} />
              <button type="submit" className="send" aria-label="Send question" disabled={!documents.length || !question.trim() || busy}><Send size={19} /></button>
            </form>
          </div>
        </section>
      </main>
    </div>
  );
}

createRoot(document.getElementById("root")).render(<App />);
