# Job CV Tailor

Job CV Tailor is a Codex skill for turning a source CV into a structured job-search and CV-tailoring workflow.

It helps Codex:

- extract and structure facts from a CV;
- search or parse current job descriptions;
- score job fit across role families;
- create job matrices;
- tailor role-specific CV versions;
- keep a truth audit so CV edits remain traceable to the source CV.

## When To Use

Use this skill when you want Codex to:

- find suitable jobs based on a CV;
- compare a CV against one or more job descriptions;
- rewrite a CV for a specific role, company, or role family;
- create ATS-friendly CV variants;
- produce a job-fit matrix;
- prepare role-specific CV, resume, cover-letter, or LinkedIn application material.

## Skill Structure

```text
job-cv-tailor/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── job-matrix-template.csv
│   └── tailored-cv-template.md
├── references/
│   ├── academic-research-cv.md
│   ├── cryptography-security-cv.md
│   ├── cv-fact-base-schema.md
│   ├── cv-tailoring-rules.md
│   ├── intake.md
│   ├── job-search-strategy.md
│   ├── ml-engineering-cv.md
│   ├── output-contracts.md
│   ├── quant-cv.md
│   ├── scoring-rubric.md
│   └── truth-audit.md
└── scripts/
    ├── build_job_matrix.py
    ├── extract_cv_text.py
    └── parse_job_description.py
```

## Installation

Copy the `job-cv-tailor` folder into your Codex skills directory:

```text
~/.codex/skills/job-cv-tailor
```

On Windows, this is usually:

```text
C:\Users\<you>\.codex\skills\job-cv-tailor
```

Then restart or refresh Codex so the skill can be discovered.

## Example Prompts

```text
Use $job-cv-tailor to search suitable jobs from my CV and create targeted CV versions.
```

```text
Use $job-cv-tailor to compare my CV with this job description and rewrite it for the role.
```

```text
Use $job-cv-tailor to create separate CV versions for cryptography research, ML engineering, and quant research.
```

## Workflow

The skill follows this workflow:

1. Extract CV text and build a structured fact base.
2. Ask only essential intake questions.
3. Search current jobs or parse supplied job descriptions.
4. Normalize jobs into a matrix.
5. Score role fit and identify gaps.
6. Tailor CV versions for selected roles.
7. Run a truth audit before delivery.

## Scripts

### `extract_cv_text.py`

Extracts text from `.pdf`, `.docx`, `.txt`, `.md`, and `.tex` CV files.

```bash
python scripts/extract_cv_text.py path/to/cv.pdf --output cv.txt
```

### `parse_job_description.py`

Parses pasted job-description text into normalized job JSON.

```bash
python scripts/parse_job_description.py jd.txt --output parsed_job.json
```

### `build_job_matrix.py`

Builds CSV and Markdown job matrices from job JSON.

```bash
python scripts/build_job_matrix.py parsed_jobs.json --cv-text cv.txt --csv job_matrix.csv --md job_matrix.md
```

## Privacy And Truthfulness

This repository contains only the reusable skill files. It should not contain a user's CV, extracted CV facts, job-search outputs, or tailored CV drafts.

The skill is designed to preserve truth:

- it treats the source CV as the factual boundary;
- it flags uncertain claims with `[CONFIRM]`;
- it reports missing job requirements as gaps;
- it avoids inventing employers, dates, degrees, publications, metrics, or skills.

## License

Add a license if you plan to publish this repository publicly.
