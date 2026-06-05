# Job Search Strategy

## Source Priority

Prefer sources in this order:

1. Official company career pages.
2. ATS-hosted company postings: Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Teamtailor.
3. University, lab, or institute pages for academic roles.
4. Reputable job boards with visible company and posting links.
5. LinkedIn, Indeed, or aggregator snippets only when the original posting cannot be accessed.

Always record the URL and access date. If a posting lacks a clear date, say "date not visible" rather than guessing.

## Query Patterns

Build searches from the CV facts and user constraints.

Role-family examples:

```text
"machine learning engineer" "PhD" "London" "Greenhouse"
"research scientist" "cryptography" "postdoc" "university"
"quant researcher" "Python" "probability" "London"
"quant developer" "C++" "Python" "graduate"
"software engineer" "distributed systems" "visa sponsorship"
"security engineer" "cryptography" "remote"
site:greenhouse.io "machine learning engineer" "London"
site:jobs.ashbyhq.com "research scientist" "cryptography"
site:lever.co "quant developer" "Python"
site:myworkdayjobs.com "graduate software engineer" "London"
```

Company-specific examples:

```text
site:company.com/careers "machine learning engineer"
site:boards.greenhouse.io/company "research scientist"
site:jobs.lever.co/company "software engineer"
```

## Search Procedure

1. Extract 8-15 search terms from the CV fact base: methods, tools, domain areas, seniority, degrees, locations.
2. Generate 3-5 role-family queries.
3. Search each query and open promising results.
4. Prefer recent and still-open postings.
5. Collect 5-15 postings unless the user asked for a different number.
6. Deduplicate reposts and agency mirrors.
7. Keep roles that have enough JD detail to support tailoring.

## Data To Capture

For each posting, capture:

- `id`: short stable ID, such as `job01`.
- `company`
- `title`
- `location`
- `url`
- `source`
- `date_posted` or `date_visible`
- `accessed`
- `role_family`
- `seniority`
- `must_have`
- `nice_to_have`
- `responsibilities`
- `keywords`
- `notes`

Use a JSON array when feeding jobs into `scripts/build_job_matrix.py`.

## Source Cautions

- Job listings expire; say when a link appears stale or inaccessible.
- Aggregators can be inaccurate; verify with original postings when possible.
- Do not treat a generic company careers page as a JD.
- Do not infer sponsorship, remote status, or compensation unless the posting states it.
- For "latest" or "current" job searches, browsing is required.
