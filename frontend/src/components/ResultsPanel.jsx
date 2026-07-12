import React, { useState } from "react";
import "./ResultsPanel.css";

export default function ResultsPanel({ result, onReset }) {
  return (
    <div className="results">
      <SkillGaps
        matched={result.matched_skills}
        missing={result.missing_skills}
        niceToHave={result.nice_to_have_gaps}
      />

      <BulletSection bullets={result.rewritten_bullets} />

      <PaperDoc
        stamp="Cover letter — draft 1"
        text={result.cover_letter}
      />

      <PaperDoc stamp="Why do you fit this role?" text={result.why_fit} />

      {result.retrieved_examples?.length > 0 && (
        <ReferenceClippings examples={result.retrieved_examples} />
      )}

      <button className="reset-btn" onClick={onReset}>
        ← Start a new review
      </button>
    </div>
  );
}

function SkillGaps({ matched, missing, niceToHave }) {
  return (
    <section className="section">
      <span className="mono-label section-label">Skill gap diagnosis</span>
      <div className="chip-groups">
        <ChipGroup title="Already demonstrated" tone="green" items={matched} />
        <ChipGroup title="Missing — worth addressing" tone="red" items={missing} />
        <ChipGroup title="Nice to have" tone="amber" items={niceToHave} />
      </div>
    </section>
  );
}

function ChipGroup({ title, tone, items }) {
  if (!items || items.length === 0) return null;
  return (
    <div className="chip-group">
      <span className="chip-group-title">{title}</span>
      <div className="chips">
        {items.map((item) => (
          <span key={item} className={`chip chip-${tone}`}>
            {item}
          </span>
        ))}
      </div>
    </div>
  );
}

function BulletSection({ bullets }) {
  if (!bullets || bullets.length === 0) {
    return (
      <section className="section">
        <span className="mono-label section-label">Bullet rewrites</span>
        <p className="empty-note">
          No clear bullet points were detected in the resume text, so nothing
          to mark up here.
        </p>
      </section>
    );
  }
  return (
    <section className="section">
      <span className="mono-label section-label">Bullet rewrites</span>
      <div className="paper">
        {bullets.map((b, i) => (
          <div className="markup-row" key={i}>
            <p className="markup-original">
              <s>{b.original}</s>
            </p>
            <p className="markup-rewritten">{b.rewritten}</p>
            {b.why && <p className="markup-why">↳ {b.why}</p>}
          </div>
        ))}
      </div>
    </section>
  );
}

function PaperDoc({ stamp, text }) {
  const [copied, setCopied] = useState(false);

  function copy() {
    navigator.clipboard.writeText(text).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    });
  }

  return (
    <section className="section">
      <div className="paper-doc-header">
        <span className="mono-label section-label">{stamp}</span>
        <button className="copy-btn" onClick={copy}>
          {copied ? "Copied" : "Copy"}
        </button>
      </div>
      <div className="paper doc-text">{text}</div>
    </section>
  );
}

function ReferenceClippings({ examples }) {
  return (
    <section className="section">
      <span className="mono-label section-label">
        Retrieved from knowledge base (RAG)
      </span>
      <div className="clippings">
        {examples.map((ex, i) => (
          <div className="clipping" key={i}>
            <span className="clipping-domain mono-label">{ex.domain}</span>
            <p>{ex.text}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
