#!/usr/bin/env python3
"""Parse pasted job descriptions into normalized job JSON.

This script is intentionally heuristic and dependency-free. It extracts a useful
first-pass structure for the job-cv-tailor workflow, then Codex should review and
correct the result against the original JD.

Usage:
    python parse_job_description.py jd.txt
    python parse_job_description.py jd.txt --id job03 --url https://... --output job.json
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path
from typing import Iterable


SECTION_ALIASES = {
    "responsibilities": [
        "responsibilities",
        "what you will do",
        "what you'll do",
        "the role",
        "role overview",
        "about the role",
        "key responsibilities",
        "you will",
    ],
    "must_have": [
        "requirements",
        "required qualifications",
        "minimum qualifications",
        "must have",
        "what we require",
        "you have",
        "basic qualifications",
        "essential",
    ],
    "nice_to_have": [
        "preferred qualifications",
        "nice to have",
        "bonus",
        "preferred",
        "desirable",
        "it would be great",
        "additional qualifications",
    ],
}


ROLE_FAMILY_KEYWORDS = {
    "Academic/Research": [
        "research scientist",
        "postdoc",
        "phd",
        "publication",
        "research agenda",
        "lab",
    ],
    "ML/Data": [
        "machine learning",
        "ml engineer",
        "data scientist",
        "pytorch",
        "tensorflow",
        "model evaluation",
        "llm",
        "deep learning",
        "data pipeline",
    ],
    "Quant": [
        "quant",
        "trading",
        "alpha",
        "portfolio",
        "risk model",
        "stochastic",
        "time series",
    ],
    "Security/Cryptography": [
        "cryptography",
        "security",
        "zero knowledge",
        "zk",
        "privacy",
        "protocol",
        "formal verification",
        "threat model",
    ],
    "Software Engineering": [
        "software engineer",
        "backend",
        "distributed system",
        "api",
        "microservice",
        "cloud",
        "infrastructure",
    ],
}


KEYWORD_PATTERNS = [
    r"\bPython\b",
    r"\bC\+\+\b",
    r"\bC#\b",
    r"\bJava\b",
    r"\bJavaScript\b",
    r"\bTypeScript\b",
    r"\bSQL\b",
    r"\bPyTorch\b",
    r"\bTensorFlow\b",
    r"\bJAX\b",
    r"\bscikit-learn\b",
    r"\bKubernetes\b",
    r"\bDocker\b",
    r"\bAWS\b",
    r"\bGCP\b",
    r"\bAzure\b",
    r"\bSpark\b",
    r"\bKafka\b",
    r"\bLinux\b",
    r"\bGit\b",
    r"\bmachine learning\b",
    r"\bdeep learning\b",
    r"\bLLM[s]?\b",
    r"\bNLP\b",
    r"\bcomputer vision\b",
    r"\bstatistics\b",
    r"\bprobability\b",
    r"\boptimization\b",
    r"\bcryptography\b",
    r"\bsecurity\b",
    r"\bdistributed systems?\b",
    r"\bdata pipelines?\b",
]


def read_text(path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(errors="replace")


def clean_lines(text: str) -> list[str]:
    lines = []
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = re.sub(r"\s+", " ", raw).strip()
        line = line.strip(" -*•\t")
        if line:
            lines.append(line)
    return lines


def normalized_heading(line: str) -> str | None:
    candidate = line.strip().strip(":").lower()
    candidate = re.sub(r"[^a-z0-9' ]+", "", candidate)
    for section, aliases in SECTION_ALIASES.items():
        if candidate in aliases:
            return section
    return None


def collect_sections(lines: list[str]) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {
        "responsibilities": [],
        "must_have": [],
        "nice_to_have": [],
    }
    current: str | None = None

    for line in lines:
        heading = normalized_heading(line)
        if heading:
            current = heading
            continue

        if current and len(line) > 2:
            sections[current].append(line)

    return sections


def first_matching_line(lines: Iterable[str], patterns: Iterable[str]) -> str:
    for line in lines:
        for pattern in patterns:
            match = re.search(pattern, line, flags=re.IGNORECASE)
            if match:
                return match.group(1).strip() if match.groups() else line.strip()
    return "unknown"


def infer_title(lines: list[str], fallback: str | None) -> str:
    if fallback:
        return fallback

    for line in lines[:12]:
        if len(line) <= 90 and re.search(
            r"\b(engineer|scientist|researcher|developer|analyst|intern|postdoc|phd|security|quant)\b",
            line,
            flags=re.IGNORECASE,
        ):
            return line
    return "unknown"


def infer_company(lines: list[str], fallback: str | None) -> str:
    if fallback:
        return fallback
    return first_matching_line(
        lines[:30],
        [
            r"Company:\s*(.+)",
            r"Employer:\s*(.+)",
            r"About ([A-Z][A-Za-z0-9 .&-]{2,60})",
            r"Join ([A-Z][A-Za-z0-9 .&-]{2,60})",
        ],
    )


def infer_location(lines: list[str], fallback: str | None) -> str:
    if fallback:
        return fallback
    return first_matching_line(
        lines[:40],
        [
            r"Location:\s*(.+)",
            r"Office:\s*(.+)",
            r"Based in\s+(.+)",
            r"\b(London|Cambridge|Oxford|Manchester|New York|San Francisco|Remote|Hybrid|On-site)\b",
        ],
    )


def infer_seniority(text: str) -> str:
    lowered = text.lower()
    if re.search(r"\b(intern|internship)\b", lowered):
        return "Internship"
    if re.search(r"\b(graduate|entry[- ]level|junior|new grad)\b", lowered):
        return "Entry/Graduate"
    if re.search(r"\b(senior|staff|principal|lead)\b", lowered):
        return "Senior"
    if re.search(r"\b(manager|head of|director)\b", lowered):
        return "Leadership"
    return "unknown"


def infer_role_family(text: str) -> str:
    lowered = text.lower()
    scores = []
    for family, keywords in ROLE_FAMILY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in lowered)
        scores.append((score, family))
    scores.sort(reverse=True)
    return scores[0][1] if scores and scores[0][0] else "unknown"


def extract_keywords(text: str) -> list[str]:
    found = []
    seen = set()
    for pattern in KEYWORD_PATTERNS:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            value = match.group(0)
            key = value.lower()
            if key not in seen:
                seen.add(key)
                found.append(value)
    return found


def fallback_bullets(lines: list[str], marker_words: list[str]) -> list[str]:
    bullets = []
    for line in lines:
        lowered = line.lower()
        if any(word in lowered for word in marker_words):
            bullets.append(line)
    return bullets[:12]


def parse_job(
    text: str,
    job_id: str,
    url: str,
    source: str,
    company: str | None,
    title: str | None,
    location: str | None,
) -> dict[str, object]:
    lines = clean_lines(text)
    sections = collect_sections(lines)

    responsibilities = sections["responsibilities"] or fallback_bullets(
        lines, ["build", "develop", "design", "research", "work with", "own", "lead"]
    )
    must_have = sections["must_have"] or fallback_bullets(
        lines, ["required", "experience", "proficient", "degree", "knowledge", "years"]
    )
    nice_to_have = sections["nice_to_have"] or fallback_bullets(
        lines, ["preferred", "bonus", "nice", "desirable", "familiarity"]
    )

    return {
        "id": job_id,
        "company": infer_company(lines, company),
        "title": infer_title(lines, title),
        "location": infer_location(lines, location),
        "url": url,
        "source": source,
        "date_visible": "unknown",
        "accessed": date.today().isoformat(),
        "role_family": infer_role_family(text),
        "seniority": infer_seniority(text),
        "must_have": must_have[:12],
        "nice_to_have": nice_to_have[:12],
        "responsibilities": responsibilities[:12],
        "keywords": extract_keywords(text),
        "notes": "Heuristic parse; review against original JD before tailoring.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse a job description into JSON.")
    parser.add_argument("input", type=Path, help="Text file containing the JD")
    parser.add_argument("--id", default="job01", help="Job ID to use")
    parser.add_argument("--url", default="", help="Source URL")
    parser.add_argument("--source", default="pasted JD", help="Source label")
    parser.add_argument("--company", help="Company override")
    parser.add_argument("--title", help="Title override")
    parser.add_argument("--location", help="Location override")
    parser.add_argument("--output", "-o", type=Path, help="Output JSON path")
    args = parser.parse_args()

    text = read_text(args.input)
    parsed = parse_job(
        text=text,
        job_id=args.id,
        url=args.url,
        source=args.source,
        company=args.company,
        title=args.title,
        location=args.location,
    )

    payload = json.dumps(parsed, indent=2, ensure_ascii=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
