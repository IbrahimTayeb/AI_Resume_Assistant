"""
llm_service.py
All calls to the Anthropic API live here. Each function returns parsed,
structured data (not raw model text) so the FastAPI layer and frontend
can stay simple.
"""
import json
import os
from typing import Dict, List

import anthropic

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5")
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def _call(system: str, user: str, max_tokens: int = 1500) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def _parse_json(raw: str):
    """Model output should be pure JSON; strip code fences defensively."""
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        cleaned = cleaned.split("\n", 1)[-1] if "\n" in cleaned else cleaned
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:]
    return json.loads(cleaned)


def identify_missing_skills(resume_text: str, job_description: str) -> Dict:
    system = (
        "You are a precise technical recruiter. Compare a resume against a "
        "job description and identify skill gaps. Respond with ONLY valid "
        "JSON, no preamble, no markdown fences."
    )
    user = f"""Resume:
{resume_text}

Job Description:
{job_description}

Return JSON with exactly this shape:
{{
  "matched_skills": ["skill the resume already demonstrates that the job wants"],
  "missing_skills": ["skill the job wants that the resume does not clearly show"],
  "nice_to_have_gaps": ["lower-priority skills mentioned in the JD but absent from the resume"]
}}
Keep each list to at most 8 items, ordered by importance to the role."""
    return _parse_json(_call(system, user, max_tokens=1000))


def rewrite_bullets(
    bullets: List[str], job_description: str, examples: List[Dict]
) -> List[Dict]:
    if not bullets:
        return []

    examples_block = "\n".join(f"- {ex['text']}" for ex in examples) or "(none)"
    system = (
        "You are an expert resume writer. Rewrite resume bullet points to be "
        "more impactful for a specific job: lead with strong action verbs, "
        "quantify impact wherever plausible from context, and align "
        "phrasing with the target job description without fabricating "
        "facts not implied by the original bullet. Respond with ONLY valid "
        "JSON, no preamble, no markdown fences."
    )
    user = f"""Job Description:
{job_description}

Well-phrased example bullets for style reference (do not copy facts from these, only tone/structure):
{examples_block}

Candidate's original bullets:
{json.dumps(bullets, indent=2)}

Return JSON: a list of objects, one per input bullet, in the same order, each shaped:
{{"original": "...", "rewritten": "...", "why": "one short sentence on what changed and why"}}"""
    return _parse_json(_call(system, user, max_tokens=2000))


def generate_cover_letter(
    resume_text: str, job_description: str, company_name: str = "", role_title: str = ""
) -> str:
    system = (
        "You are an expert career writer. Write a concise, specific, "
        "non-generic cover letter (250-350 words) grounded only in facts "
        "present in the resume. No placeholders like [Company Name] unless "
        "truly unknown -- use the provided company/role if given. Plain "
        "text only, no markdown."
    )
    user = f"""Resume:
{resume_text}

Job Description:
{job_description}

Company name (may be blank): {company_name}
Role title (may be blank): {role_title}

Write the cover letter now."""
    return _call(system, user, max_tokens=900)


def answer_why_fit(resume_text: str, job_description: str) -> str:
    system = (
        "You are helping a candidate prepare for an interview. Answer the "
        "question 'Why do you fit this role?' in first person, as the "
        "candidate, using only facts grounded in their resume. 120-180 "
        "words, confident but specific, no generic filler. Plain text only."
    )
    user = f"""Resume:
{resume_text}

Job Description:
{job_description}

Write the answer now, in first person as the candidate."""
    return _call(system, user, max_tokens=500)
