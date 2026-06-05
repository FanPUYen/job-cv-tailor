---
name: job-cv-tailor
description: Search current job postings from a user's CV, analyze fit against job descriptions, and tailor targeted CV or resume versions for specific roles, companies, role families, internships, research positions, graduate jobs, or career pivots. Use when the user asks to find suitable jobs from their CV, compare their CV with job descriptions, make an ATS-friendly CV for a job posting, rewrite a CV for different roles, produce a job-fit matrix, or create role-specific CV, resume, cover-letter, LinkedIn, or application materials from a source CV.
---

# Job CV Tailor

## Overview

Use this skill to turn a source CV into a job-search and CV-tailoring workflow. Preserve truth, ground job analysis in current postings or user-provided JDs, and produce traceable role-specific CV versions.

## Core Workflow

1. **Ingest the CV**
   - Accept `.pdf`, `.docx`, `.txt`, `.md`, `.tex`, or pasted text.
   - Use `scripts/extract_cv_text.py` when extracting text from a file is useful.
   - Build a compact fact base using `references/cv-fact-base-schema.md`: education, experience, projects, publications, skills, achievements, constraints, and claims that must not be changed.

2. **Clarify only essential targeting gaps**
   - If the user provides role, location, seniority, language, or format constraints, use them.
   - If constraints are missing but inferable, proceed with clearly stated assumptions.
   - Use `references/intake.md` to ask the smallest necessary set of questions when a missing preference materially changes the search, such as country, visa sponsorship, or whether academic roles should be included.

3. **Search or parse jobs**
   - If the user provides JD text or links, use those as primary sources.
   - If the user asks to find jobs, browse current job postings. Prefer official company career pages, Greenhouse, Lever, Ashby, Workday, LinkedIn-visible snippets, Wellfound, university pages, and reputable job boards.
   - Capture source URL, access date, role title, company, location, seniority, required skills, preferred skills, responsibilities, and notable wording.
   - Read `references/job-search-strategy.md` for query patterns and source-quality rules.
   - Use `scripts/parse_job_description.py` to normalize pasted JD text into job JSON when helpful.

4. **Normalize and score**
   - Group postings into role families before tailoring when there are many results.
   - Score fit using `references/scoring-rubric.md`.
   - Use `scripts/build_job_matrix.py` to turn a JSON job list into CSV/Markdown when helpful.
   - Report gaps honestly and separate hard blockers from improvable presentation gaps.

5. **Tailor CV versions**
   - Read `references/cv-tailoring-rules.md` before rewriting bullets or summaries.
   - Read the relevant domain pack before tailoring specialized versions: `references/academic-research-cv.md`, `references/ml-engineering-cv.md`, `references/quant-cv.md`, or `references/cryptography-security-cv.md`.
   - Create one CV per selected role, role family, or specific JD.
   - Reorder, reframe, and compress content to fit the target; do not invent employers, dates, degrees, publications, metrics, responsibilities, or skill proficiency.
   - Mark any claim that needs user confirmation with `[CONFIRM]`.
   - Run the final pass described in `references/truth-audit.md` before delivery.

6. **Deliver traceable outputs**
   - Include a job matrix, fit analysis, tailored CV files, and change notes when the task is end-to-end.
   - Use `assets/tailored-cv-template.md` and `assets/job-matrix-template.csv` as output shape examples.
   - Read `references/output-contracts.md` for recommended filenames and report structure.

## Decision Rules

- **Current job search requested**: Browse. Job openings change quickly.
- **Specific JD supplied**: Do not search unless the user asks for comparable roles or verification.
- **No target supplied**: Infer 3-5 plausible role families from the CV, search a small representative set, and ask the user to choose before producing many CV variants.
- **Multiple role families**: Produce separate CV versions; avoid one generic CV that weakly targets everything.
- **Academic and industry mixed**: Keep separate versions unless the user explicitly wants a hybrid CV.
- **CV format exists**: Preserve the original format when practical, especially LaTeX or Word; otherwise produce Markdown first and offer export-ready structure.
- **Pasted JD without company metadata**: Parse the JD, infer missing fields conservatively, and mark unknown company, location, seniority, or date as `unknown`.

## Truth And Safety

- Treat the source CV as the factual boundary.
- Make accomplishments sharper only when supported by source evidence.
- Convert vague bullets into impact-oriented bullets using existing facts, not invented metrics.
- Keep a change log that explains what was emphasized, de-emphasized, reordered, removed, or flagged for confirmation.
- Cite job-posting sources in the analysis and include access dates for searched roles.

## Bundled Resources

- `scripts/extract_cv_text.py`: Extract text from common CV file formats.
- `scripts/parse_job_description.py`: Normalize pasted JD text into JSON fields.
- `scripts/build_job_matrix.py`: Convert normalized job-post JSON into CSV and Markdown matrices with optional keyword coverage.
- `references/intake.md`: Minimal intake questions and assumption rules.
- `references/cv-fact-base-schema.md`: Structured source-CV fact schema.
- `references/cv-tailoring-rules.md`: CV rewriting and ATS rules.
- `references/job-search-strategy.md`: Search query patterns and source standards.
- `references/scoring-rubric.md`: Fit scoring rubric.
- `references/truth-audit.md`: Final audit for source-traceable CV edits.
- `references/academic-research-cv.md`: Academic and research CV tailoring.
- `references/ml-engineering-cv.md`: ML and data engineering CV tailoring.
- `references/quant-cv.md`: Quant research and quant developer tailoring.
- `references/cryptography-security-cv.md`: Cryptography and security role tailoring.
- `references/output-contracts.md`: Expected deliverables and filenames.
- `assets/tailored-cv-template.md`: Markdown CV template.
- `assets/job-matrix-template.csv`: Job matrix column template.
