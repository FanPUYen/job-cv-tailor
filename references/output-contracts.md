# Output Contracts

Use these deliverables for end-to-end job search and CV tailoring tasks. Adjust only when the user requests a different format.

## Recommended Files

- `cv_fact_base.md`: Structured source-CV facts and truth boundary.
- `parsed_jobs.json`: Normalized jobs parsed from JD text or search results.
- `job_search_matrix.csv`: Normalized job postings and fit scores.
- `job_search_matrix.md`: Human-readable matrix with links and notes.
- `fit_analysis.md`: Role-family clusters, ranking, gaps, and recommendations.
- `cv_<role-or-company>.md`: Tailored CV version.
- `changes_<role-or-company>.md`: Explanation of edits and truth checks.
- `cover_letter_<role-or-company>.md`: Optional, only when requested.

For Codex desktop projectless work, place user-facing deliverables in the current workspace `outputs/` directory unless the user asks for another location.

## CV Fact Base Shape

```markdown
# CV Fact Base

## Candidate Snapshot

## Education

## Experience

## Projects

## Publications

## Skills

## Awards And Certifications

## Constraints And Preferences

## Claims Not To Change

## Claims Needing Confirmation
```

## Fit Analysis Shape

```markdown
# Fit Analysis

Access date: YYYY-MM-DD
Source CV: filename or pasted text

## Role Family Ranking

| Rank | Role family | Fit | Why | Main gaps | Recommendation |

## Job Matrix Summary

| ID | Company | Title | Location | Fit | Source |

## Detailed Notes

### job01 - Company, Title

- Source:
- Must-have match:
- Gaps:
- Tailoring angle:
- Apply decision:
```

## Change Log Shape

```markdown
# Changes For <Role Or Company>

## Target

## Strategy

## Major Edits

## Keywords Added Or Emphasized

## Content De-Emphasized Or Removed

## Truth And Confirmation Checks

| Tailored claim | Source evidence | Status | Note |
| --- | --- | --- | --- |

## Remaining Gaps
```

Use the audit table for heavily rewritten CVs or any CV containing `[CONFIRM]`.

## Source Citation Rules

- Include a Markdown link for each job posting source.
- Include access date for searched postings.
- Quote only short phrases from JDs; mostly paraphrase requirements.
- If a posting is inaccessible, say so and do not use it for detailed tailoring.

## Completion Checklist

- Job sources are current or supplied by user.
- Parsed job fields have been checked against source JDs.
- CV facts are separated from inferred positioning.
- Fit scores have clear reasons.
- Tailored CV versions do not fabricate facts.
- Change logs explain meaningful edits.
- Confirmation markers are resolved or explicitly called out.
- User can tell which CV version belongs to which target.
