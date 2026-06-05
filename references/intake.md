# Intake

Use this only when missing information materially changes the job search or CV versioning. Prefer assumptions over long questionnaires when the answer is inferable from the CV or user request.

## Minimal Questions

Ask at most 3 questions at a time. Prioritize:

1. Target geography: country, city, remote/hybrid/on-site.
2. Role type: internship, graduate, full-time, research role, PhD, postdoc, contract.
3. Work authorization: visa sponsorship required, no sponsorship required, unknown.
4. Role families: software engineering, ML/data, quant, academic research, security/cryptography, other.
5. Output format: preserve source format, Markdown, LaTeX, Word, PDF.
6. Application language: English, Chinese, bilingual.

## Default Assumptions

When not specified:

- Use the CV language for CV outputs.
- Search in the user's current or CV-implied location if visible; otherwise ask before browsing.
- Include both close-fit and adjacent roles only in the first search pass.
- Produce Markdown first unless the source CV format is provided and editable.
- Treat visa sponsorship, relocation, salary, and remote status as unknown unless explicitly stated.

## Intake Note Shape

Record assumptions in the analysis deliverable:

```markdown
## Assumptions

- Location:
- Role families:
- Seniority:
- Work authorization:
- Output format:
- Language:
```

## When To Stop And Ask

Ask before continuing if:

- Location is unknown and the user asked to search current jobs.
- Visa sponsorship is likely to eliminate many roles.
- The user asks for "best jobs" without enough target direction.
- The CV suggests both academic and industry paths and the user wants only one final CV.
- The requested output format requires a source file the user has not provided.
