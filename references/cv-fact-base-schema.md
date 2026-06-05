# CV Fact Base Schema

Use this schema before tailoring. The fact base separates source facts from positioning choices.

## Fact Base Markdown

```markdown
# CV Fact Base

Source: <filename, pasted text, or URL>
Extracted: YYYY-MM-DD

## Candidate Snapshot

- Name:
- Current role/status:
- Location:
- Target constraints stated by user:
- Languages:

## Education

| Institution | Degree | Field | Dates | Notes |

## Experience

### <Organization> - <Role>

- Dates:
- Location:
- Source bullets:
- Tools/methods explicitly supported:
- Outcomes or metrics explicitly supported:
- Possible tailoring angles:

## Projects

### <Project>

- Source facts:
- Tools/methods:
- Target-relevant evidence:
- Links:

## Publications And Research

- Citation/title:
- Venue/status:
- Topic/method:
- Candidate contribution if stated:

## Skills

- Programming:
- ML/data:
- Systems/tools:
- Research/domain:
- Security/cryptography:
- Quant/math:
- Languages:

## Awards And Certifications

- Item:
- Date:
- Evidence:

## Preferences And Constraints

- Location:
- Work authorization:
- Role type:
- Seniority:
- Output format:

## Claims Not To Change

- Dates:
- Titles:
- Degrees:
- Employers:
- Publication status:

## Claims Needing Confirmation

- [CONFIRM] Claim:
- Why confirmation is needed:

## Missing But Target-Relevant

- Skill or requirement:
- Evidence status: missing / partial / unknown
```

## Extraction Rules

- Preserve original titles, institutions, dates, and publication status.
- Keep uncertain text under "Claims Needing Confirmation".
- Do not infer metrics from adjectives such as "large", "fast", or "efficient".
- Normalize tool names but keep original evidence.
- Capture links and repositories exactly when present.
- Keep source bullets available so tailored bullets remain traceable.

## Compact JSON Shape

Use this shape when scripts or job matrices benefit from structured facts:

```json
{
  "candidate": {},
  "education": [],
  "experience": [],
  "projects": [],
  "publications": [],
  "skills": {},
  "constraints": {},
  "protected_claims": [],
  "confirm_claims": [],
  "target_relevant_gaps": []
}
```
