---
name: ai-resume-critiquer
description: Reviews a resume (PDF, TXT, or pasted text) and gives structured, actionable feedback tailored to a target job role, covering clarity, skills, achievement bullets, formatting/ATS compatibility, missing keywords, and rewritten bullets. Use when the user asks to review, critique, improve, or tailor a resume or CV.
---

# AI Resume Critiquer

Give a resume an honest, specific review aimed at a target role, the way an experienced recruiter and career coach would.

## Workflow

1. **Get the resume text.**
   - PDF: run `python3 scripts/extract_text.py <path-to-resume.pdf>` (or `uv run scripts/extract_text.py <path>`; uv installs the `pypdf` dependency automatically). If it says `pypdf` is missing, run `pip install pypdf` and try again.
   - TXT or Markdown: read the file directly.
   - Pasted text: use it as-is.
   - If the extracted text is empty or garbled, the PDF is probably a scanned image. Tell the user and ask for a text-based PDF or the pasted text. Do not guess at the content.

2. **Get the target role.** If the user didn't name one, ask once. If they don't want to name one, review for general job applications.

3. **Review the resume** against the rubric in `references/review-rubric.md`. Read that file before you write the review.

4. **Write the feedback** in the output format the rubric gives. Put the highest-impact fixes first.

## Rules

- Quote the user's actual bullets when you criticize them, and give a stronger rewrite for each.
- Never invent achievements, metrics, employers, or dates. If a rewrite needs a number the resume doesn't have, use a placeholder like `[X%]` and tell the user to fill it in.
- Be direct but constructive. Don't pad the review with praise.
- Treat the resume as private: don't send it to any outside service.
