import React, { useState } from "react";
import UploadForm from "./components/UploadForm.jsx";
import ResultsPanel from "./components/ResultsPanel.jsx";
import "./App.css";

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

export default function App() {
  const [status, setStatus] = useState("idle"); // idle | loading | done | error
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function handleSubmit({ resumeFile, jobDescription, companyName, roleTitle }) {
    setStatus("loading");
    setError("");
    setResult(null);

    const form = new FormData();
    form.append("resume", resumeFile);
    form.append("job_description", jobDescription);
    form.append("company_name", companyName);
    form.append("role_title", roleTitle);

    try {
      const res = await fetch(`${API_BASE}/api/analyze`, {
        method: "POST",
        body: form,
      });
      if (!res.ok) {
        const payload = await res.json().catch(() => ({}));
        throw new Error(payload.detail || `Request failed (${res.status})`);
      }
      const data = await res.json();
      setResult(data);
      setStatus("done");
    } catch (e) {
      setError(e.message || "Something went wrong.");
      setStatus("error");
    }
  }

  function handleReset() {
    setStatus("idle");
    setResult(null);
    setError("");
  }

  return (
    <div className="app-shell">
      <header className="masthead">
        <div className="masthead-top">
          <span className="mono-label">Case File — Application Review</span>
          <span className="mono-label">{today()}</span>
        </div>
        <h1>Redline</h1>
        <p className="masthead-sub">
          Upload a resume and a job posting. Get it marked up like an editor
          would: what's missing, what to rewrite, and the pitch to go with it.
        </p>
      </header>

      <main>
        {status !== "done" && (
          <UploadForm onSubmit={handleSubmit} loading={status === "loading"} />
        )}

        {status === "error" && (
          <div className="error-strip">
            <strong>Couldn't complete the review.</strong> {error}
          </div>
        )}

        {status === "done" && result && (
          <ResultsPanel result={result} onReset={handleReset} />
        )}
      </main>

      <footer className="page-footer mono-label">
        Redline runs your resume and job description through an LLM — always
        proofread the output before sending it anywhere.
      </footer>
    </div>
  );
}

function today() {
  return new Date().toLocaleDateString(undefined, {
    year: "numeric",
    month: "short",
    day: "2-digit",
  });
}
