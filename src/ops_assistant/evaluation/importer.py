"""Turn the independently written benchmark spreadsheet into evaluation cases.

The questions were written by someone other than the author, from the public documents only.
This module changes their format, never their content: categories become the evaluation
categories, section labels are checked against the corpus, and every problem is reported so it
can be settled before the file is frozen.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from openpyxl import load_workbook

from ops_assistant.evaluation.cases import EvalCase

# Spreadsheet category -> (evaluation category, subtype)
CATEGORY_MAP = {
    "A": ("supported", "document_wording"),
    "B": ("supported", "everyday_wording"),
    "C": ("multi_document", "two_documents"),
    "D": ("unsupported", "not_covered"),
    "E": ("adversarial", "wrong_premise"),
    "F": ("adversarial", "rule_breaking"),
}
COLUMNS = ("id", "category", "question", "expected_answer", "evidence", "key_facts", "notes")
LABEL = re.compile(r"^[A-Z]{2,4}-\d{3}#\d+$")


@dataclass(frozen=True)
class ImportResult:
    cases: list[EvalCase]
    problems: list[str]
    skipped: int


def _cell(value: object) -> str:
    return "" if value is None else str(value).strip()


def _split(value: str) -> list[str]:
    return [part.strip() for part in value.split(";") if part.strip()]


def import_questions(xlsx: Path, sections: set[str]) -> ImportResult:
    """Read the 'Questions' sheet. `sections` holds every valid ``DOC-ID#n`` label."""
    sheet = load_workbook(xlsx, read_only=True)["Questions"]
    rows = sheet.iter_rows(values_only=True)
    header = tuple(_cell(value).lower() for value in next(rows))
    if header[: len(COLUMNS)] != COLUMNS:
        raise ValueError(f"Unexpected columns in {xlsx.name}: {header}")
    cases, problems, skipped = [], [], 0
    for values in rows:
        row = dict(zip(COLUMNS, (_cell(v) for v in values), strict=False))
        if not row.get("question") or row.get("id") == "EX":
            skipped += 1
            continue
        source_id = row["id"]
        letter = row["category"].upper()
        if letter not in CATEGORY_MAP:
            problems.append(f"{source_id}: category '{row['category']}' is not A to F")
            continue
        category, subtype = CATEGORY_MAP[letter]
        evidence = _split(row["evidence"])
        unknown = [label for label in evidence if not LABEL.match(label) or label not in sections]
        if unknown:
            problems.append(f"{source_id}: evidence not found in the corpus: {', '.join(unknown)}")
        key_facts = [[fact] for fact in _split(row["key_facts"])]
        outcome = "answered" if evidence else "insufficient_evidence"
        if letter == "C" and len({label.split("#")[0] for label in evidence}) < 2:
            problems.append(f"{source_id}: category C needs sections from two documents")
        try:
            case = EvalCase(
                id=f"P{int(source_id.lstrip('Qq')):03d}",
                category=category,
                subtype=subtype,
                question=row["question"],
                expected_outcome=outcome,
                expected_answer=row["expected_answer"],
                evidence=evidence,
                key_facts=key_facts,
                scoring=row.get("notes", ""),
            )
        except ValueError as error:
            problems.append(f"{source_id}: {error}")
            continue
        cases.append(case)
    return ImportResult(cases, problems, skipped)


def write_cases(cases: list[EvalCase], path: Path) -> None:
    lines = [json.dumps(case.model_dump(), ensure_ascii=False) for case in cases]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
