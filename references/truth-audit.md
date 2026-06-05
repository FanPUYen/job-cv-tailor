# Truth Audit

Run this pass before delivering tailored CVs or application materials.

## Audit Questions

For each tailored CV:

1. Does every role, date, degree, employer, publication, and award match the source CV?
2. Can every new or rewritten bullet be traced to a source fact?
3. Are metrics copied from the source, omitted, or marked `[CONFIRM]`?
4. Are JD keywords included only when the CV supports them?
5. Are missing must-have requirements reported as gaps rather than hidden?
6. Did tailoring change emphasis without changing seniority or ownership?
7. Are uncertain claims visible to the user?

## Audit Table

Include this table in the change log for high-stakes or heavily edited CVs:

```markdown
| Tailored claim | Source evidence | Status | Note |
| --- | --- | --- | --- |
| ... | ... | supported / partial / confirm / missing | ... |
```

## Status Labels

- `supported`: Directly present in the source CV.
- `partial`: Supported by adjacent facts but wording should stay conservative.
- `confirm`: Plausible but user must verify before sending.
- `missing`: Do not include in the CV; report as a gap.

## Red Flags

Remove or rewrite if a bullet:

- Adds leadership, ownership, production deployment, revenue, users, speedup, scale, or accuracy numbers not in the source.
- Turns coursework or reading into professional experience.
- Turns research prototype work into production system ownership.
- Implies finance, healthcare, security clearance, or regulated-domain experience not present.
- Converts "used" or "studied" into "expert in" without evidence.

## Final Note

If a CV contains `[CONFIRM]`, tell the user not to submit it until those claims are checked.
