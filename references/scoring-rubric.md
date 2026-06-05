# Fit Scoring Rubric

Use this rubric to compare a CV fact base with a JD or role family. Scores are guidance, not guarantees.

## Overall Fit

Score each category from 0 to 5:

- **Core skills**: required tools, methods, languages, frameworks, or research areas.
- **Experience evidence**: projects, jobs, publications, or achievements proving those skills.
- **Domain alignment**: industry, academic area, product area, or problem type.
- **Seniority alignment**: years, ownership level, degree level, leadership expectations.
- **Keyword coverage**: important JD terms that can be truthfully reflected.
- **Constraints**: location, work authorization, remote, availability, degree requirement.

Suggested interpretation:

- `5`: Strong direct evidence.
- `4`: Good evidence with minor gaps.
- `3`: Plausible adjacent evidence; CV can be tailored but gap remains.
- `2`: Weak evidence; needs explicit gap handling.
- `1`: Mostly missing.
- `0`: Hard mismatch or contradicted by the CV.

## Weighted Summary

When a single number is useful, use:

```text
overall = 0.25 * core_skills
        + 0.25 * experience_evidence
        + 0.15 * domain_alignment
        + 0.15 * seniority_alignment
        + 0.10 * keyword_coverage
        + 0.10 * constraints
```

Round to one decimal place.

## Gap Labels

Use these labels:

- `supported`: Clear evidence in CV.
- `partial`: Adjacent or weaker evidence.
- `missing`: No evidence found.
- `confirm`: Likely true but needs user confirmation.
- `hard_blocker`: Requirement seems non-negotiable and unsupported.

## Role-Family Clustering

Cluster jobs by what the CV must emphasize:

- **Research**: publications, methods, novelty, experiments, theory, grants, collaborations.
- **ML/Data**: modeling, evaluation, data pipelines, metrics, deployment, Python stack.
- **Software Engineering**: systems, APIs, testing, maintainability, scale, ownership.
- **Quant**: probability, statistics, optimization, research, coding, finance if present.
- **Security/Cryptography**: protocols, implementation, proofs, audits, secure systems.
- **Product/Applied**: user impact, cross-functional work, delivery, measurable outcomes.

## Reporting Format

For each job or cluster, report:

```text
Fit: 4.1 / 5
Best evidence: ...
Main gaps: ...
Tailoring opportunity: ...
Risk: ...
Recommendation: apply / maybe / deprioritize
```

Use "apply" only when the CV has strong evidence for most must-have requirements or the role is explicitly entry-level.
