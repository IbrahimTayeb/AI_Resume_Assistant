import React, { useRef, useState, useEffect } from "react";
import "./UploadForm.css";

const STAGES = [
  "Parsing resume",
  "Retrieving similar experience",
  "Diagnosing skill gaps",
  "Rewriting bullet points",
  "Drafting cover letter",
];

export default function UploadForm({ onSubmit, loading }) {
  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [companyName, setCompanyName] = useState("");
  const [roleTitle, setRoleTitle] = useState("");
  const [dragOver, setDragOver] = useState(false);
  const [stageIndex, setStageIndex] = useState(0);
  const inputRef = useRef(null);

  useEffect(() => {
    if (!loading) {
      setStageIndex(0);
      return;
    }
    const id = setInterval(() => {
      setStageIndex((i) => Math.min(i + 1, STAGES.length - 1));
    }, 1400);
    return () => clearInterval(id);
  }, [loading]);

  const canSubmit = resumeFile && jobDescription.trim().length > 20 && !loading;

  function handleFile(file) {
    if (file && file.type === "application/pdf") {
      setResumeFile(file);
    }
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!canSubmit) return;
    onSubmit({ resumeFile, jobDescription, companyName, roleTitle });
  }

  return (
    <form className="upload-grid" onSubmit={handleSubmit}>
      <div className="upload-col">
        <label className="mono-label field-label">01 — Resume (PDF)</label>
        <div
          className={`dropzone ${dragOver ? "drag" : ""} ${resumeFile ? "filled" : ""}`}
          onClick={() => inputRef.current?.click()}
          onDragOver={(e) => {
            e.preventDefault();
            setDragOver(true);
          }}
          onDragLeave={() => setDragOver(false)}
          onDrop={(e) => {
            e.preventDefault();
            setDragOver(false);
            handleFile(e.dataTransfer.files?.[0]);
          }}
        >
          <input
            ref={inputRef}
            type="file"
            accept="application/pdf"
            hidden
            onChange={(e) => handleFile(e.target.files?.[0])}
          />
          {resumeFile ? (
            <>
              <span className="dz-file">{resumeFile.name}</span>
              <span className="dz-hint">Click to replace</span>
            </>
          ) : (
            <>
              <span className="dz-title">Drop resume here</span>
              <span className="dz-hint">or click to browse — PDF only</span>
            </>
          )}
        </div>

        <label className="mono-label field-label" style={{ marginTop: 22 }}>
          02 — Job description
        </label>
        <textarea
          className="jd-textarea"
          placeholder="Paste the full job posting text here…"
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          rows={9}
        />

        <div className="two-col">
          <div>
            <label className="mono-label field-label">Company (optional)</label>
            <input
              className="text-input"
              value={companyName}
              onChange={(e) => setCompanyName(e.target.value)}
              placeholder="e.g. Anthropic"
            />
          </div>
          <div>
            <label className="mono-label field-label">Role title (optional)</label>
            <input
              className="text-input"
              value={roleTitle}
              onChange={(e) => setRoleTitle(e.target.value)}
              placeholder="e.g. Software Engineering Intern"
            />
          </div>
        </div>

        <button className="submit-btn" type="submit" disabled={!canSubmit}>
          {loading ? "Marking up…" : "Mark it up"}
        </button>
      </div>

      <aside className="process-col">
        <span className="mono-label">Review process</span>
        <ol className="stage-list">
          {STAGES.map((stage, i) => (
            <li
              key={stage}
              className={
                loading && i <= stageIndex
                  ? "stage active"
                  : loading
                  ? "stage"
                  : "stage idle"
              }
            >
              <span className="stage-index">{String(i + 1).padStart(2, "0")}</span>
              <span>{stage}</span>
            </li>
          ))}
        </ol>
        <p className="process-note">
          Retrieval pulls from a small knowledge base of strong example
          bullets so rewrites follow proven structure, not just guesswork.
        </p>
      </aside>
    </form>
  );
}
