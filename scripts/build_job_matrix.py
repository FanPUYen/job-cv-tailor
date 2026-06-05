#!/usr/bin/env python3
"""Build CSV and Markdown job matrices from normalized job JSON.

Input shape can be a single job object or an array of jobs:
[
  {
    "id": "job01",
    "company": "Example",
    "title": "Machine Learning Engineer",
    "location": "London",
    "url": "https://...",
    "source": "Greenhouse",
    "date_visible": "2026-06-01",
    "accessed": "2026-06-05",
    "role_family": "ML/Data",
    "seniority": "Mid",
    "must_have": ["Python", "model evaluation"],
    "nice_to_have": ["PyTorch"],
    "responsibilities": ["Build evaluation pipelines"],
    "keywords": ["Python", "PyTorch", "evaluation"],
    "fit_score": 4.1,
    "main_gaps": "Cloud deployment",
    "recommendation": "apply",
    "notes": "Strong research alignment"
  }
]

Usage:
    python build_job_matrix.py jobs.json --csv matrix.csv --md matrix.md
    python build_job_matrix.py jobs.json --cv-text cv.txt --csv matrix.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


COLUMNS = [
    "id",
    "company",
    "title",
    "location",
    "source",
    "url",
    "date_visible",
    "accessed",
    "role_family",
    "seniority",
    "fit_score",
    "keyword_coverage",
    "matched_keywords",
    "missing_keywords",
    "core_skills",
    "experience_evidence",
    "domain_alignment",
    "seniority_alignment",
    "constraints",
    "main_gaps",
    "recommendation",
    "notes",
]


def as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str):
        if not value.strip():
            return []
        parts = re.split(r";|\n|\|", value)
        if len(parts) == 1:
            parts = re.split(r",(?=\s*[A-Za-z0-9+#. -]{2,})", value)
        return [part.strip() for part in parts if part.strip()]
    return [str(value).strip()]


def normalize_keyword(keyword: str) -> str:
    return re.sub(r"\s+", " ", keyword.strip().lower())


def collect_keywords(job: dict[str, Any]) -> list[str]:
    raw: list[str] = []
    if as_list(job.get("keywords")):
        raw.extend(as_list(job.get("keywords")))
    else:
        raw.extend(as_list(job.get("must_have")))
        raw.extend(as_list(job.get("nice_to_have")))
    seen = set()
    keywords = []
    for item in raw:
        normalized = normalize_keyword(item)
        if normalized and normalized not in seen:
            seen.add(normalized)
            keywords.append(item.strip())
    return keywords


def keyword_match(cv_text: str, keywords: list[str]) -> tuple[str, str, str]:
    if not keywords:
        return "", "", ""

    haystack = normalize_keyword(cv_text)
    matched = []
    missing = []
    for keyword in keywords:
        normalized = normalize_keyword(keyword)
        if normalized and normalized in haystack:
            matched.append(keyword)
        else:
            missing.append(keyword)

    coverage = len(matched) / len(keywords)
    return f"{coverage:.2f}", "; ".join(matched), "; ".join(missing)


def value_to_cell(value: Any) -> str:
    if isinstance(value, list):
        return "; ".join(str(item) for item in value)
    if value is None:
        return ""
    return str(value)


def normalize_job(job: dict[str, Any], index: int, cv_text: str) -> dict[str, str]:
    row: dict[str, str] = {column: "" for column in COLUMNS}
    row["id"] = value_to_cell(job.get("id") or f"job{index:02d}")

    for column in COLUMNS:
        if column in {"keyword_coverage", "matched_keywords", "missing_keywords"}:
            continue
        if column in job:
            row[column] = value_to_cell(job[column])

    keywords = collect_keywords(job)
    coverage, matched, missing = keyword_match(cv_text, keywords)
    if coverage:
        row["keyword_coverage"] = coverage
        row["matched_keywords"] = matched
        row["missing_keywords"] = missing

    if not row["main_gaps"] and missing:
        row["main_gaps"] = missing

    return row


def write_csv(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def escape_md(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def write_markdown(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    display_columns = [
        "id",
        "company",
        "title",
        "location",
        "role_family",
        "fit_score",
        "keyword_coverage",
        "recommendation",
        "url",
    ]
    lines = []
    lines.append("| " + " | ".join(display_columns) + " |")
    lines.append("| " + " | ".join("---" for _ in display_columns) + " |")
    for row in rows:
        lines.append(
            "| "
            + " | ".join(escape_md(row.get(column, "")) for column in display_columns)
            + " |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a job matrix from JSON.")
    parser.add_argument("jobs_json", type=Path, help="JSON array of normalized jobs")
    parser.add_argument("--cv-text", type=Path, help="Optional extracted CV text")
    parser.add_argument("--csv", dest="csv_path", type=Path, help="CSV output path")
    parser.add_argument("--md", dest="md_path", type=Path, help="Markdown output path")
    args = parser.parse_args()

    jobs_data = json.loads(args.jobs_json.read_text(encoding="utf-8"))
    if isinstance(jobs_data, dict):
        jobs = [jobs_data]
    elif isinstance(jobs_data, list):
        jobs = jobs_data
    else:
        raise ValueError("jobs_json must contain a JSON object or array")

    cv_text = ""
    if args.cv_text:
        cv_text = args.cv_text.read_text(encoding="utf-8", errors="replace")

    rows = [
        normalize_job(job, index + 1, cv_text)
        for index, job in enumerate(jobs)
        if isinstance(job, dict)
    ]

    if not args.csv_path and not args.md_path:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0

    if args.csv_path:
        write_csv(rows, args.csv_path)
    if args.md_path:
        write_markdown(rows, args.md_path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
