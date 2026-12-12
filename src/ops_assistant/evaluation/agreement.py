"""A second reviewer for a sample of an answer run, and how far the two reviewers agree.

The first reviewer marks every answer in ``review.xlsx``. A second reviewer, who did not see
those marks, marks a random sample of the same answers in ``review_second.xlsx``: the same
rows and layout, with the mark columns empty. The sample is drawn with a fixed seed, so it can
be drawn again and checked.

Agreement is reported per question (Correct? and Supported?) as the share of identical marks
and as Cohen's kappa, which discounts the agreement two reviewers would reach by chance given
how often each uses each mark. Every disagreement is listed for discussion.
"""

from __future__ import annotations

import csv
import json
import random
from collections import Counter
from pathlib import Path

from ops_assistant.evaluation.review import INPUT_COLUMNS, ReviewMark

SEED = 20261213


def sample_ids(case_ids: list[str], n: int, seed: int = SEED) -> list[str]:
    ordered = sorted(case_ids)
    chosen = random.Random(seed).sample(ordered, min(n, len(ordered)))
    return sorted(chosen)


def write_second_review(run_dir: Path, n: int = 50, seed: int = SEED) -> Path:
    """Copy review.xlsx with only the sampled rows and empty mark columns."""
    from openpyxl import load_workbook

    source = run_dir / "review.xlsx"
    book = load_workbook(source)
    sheet = book["Review"]
    headers = [cell.value for cell in sheet[1]]
    case_column = headers.index("Case") + 1
    mark_columns = [headers.index(name) + 1 for name in INPUT_COLUMNS]
    rows = {
        str(sheet.cell(row, case_column).value): row
        for row in range(2, sheet.max_row + 1)
        if sheet.cell(row, case_column).value
    }
    keep = set(sample_ids(list(rows), n, seed))
    for case_id, row in sorted(rows.items(), key=lambda item: -item[1]):
        if case_id not in keep:
            sheet.delete_rows(row)
            continue
        for column in mark_columns:
            sheet.cell(row, column).value = None
    target = run_dir / "review_second.xlsx"
    book.save(target)
    (run_dir / "review_second_sample.json").write_text(
        json.dumps({"seed": seed, "n": len(keep), "cases": sorted(keep)}, indent=2) + "\n",
        encoding="utf-8",
    )
    return target


def cohen_kappa(first: list[str], second: list[str]) -> float | None:
    """Unweighted Cohen's kappa; None when chance agreement is total (one label only)."""
    total = len(first)
    if total == 0:
        return None
    observed = sum(a == b for a, b in zip(first, second, strict=True)) / total
    counts_a, counts_b = Counter(first), Counter(second)
    expected = sum(counts_a[label] * counts_b[label] for label in counts_a) / total**2
    if expected == 1:
        return None
    return (observed - expected) / (1 - expected)


def agreement(
    first: dict[str, ReviewMark], second: dict[str, ReviewMark]
) -> tuple[dict, list[dict]]:
    """Compare the marks on the cases both reviewers marked."""
    both = sorted(
        case for case in set(first) & set(second) if first[case].correct and second[case].correct
    )
    summary: dict = {"cases_compared": len(both)}
    rows = []
    for field in ("correct", "supported"):
        a = [getattr(first[c], field) for c in both]
        b = [getattr(second[c], field) for c in both]
        same = sum(x == y for x, y in zip(a, b, strict=True))
        kappa = cohen_kappa(a, b)
        summary[field] = {
            "agree": same,
            "share": round(same / len(both), 3) if both else None,
            "kappa": None if kappa is None else round(kappa, 3),
        }
    for case in both:
        f, s = first[case], second[case]
        if (f.correct, f.supported) != (s.correct, s.supported):
            rows.append(
                {
                    "case_id": case,
                    "first_correct": f.correct,
                    "second_correct": s.correct,
                    "first_supported": f.supported,
                    "second_supported": s.supported,
                    "first_notes": f.notes,
                    "second_notes": s.notes,
                }
            )
    return summary, rows


def write_agreement(run_dir: Path, first: Path, second: Path) -> dict:
    from ops_assistant.evaluation.review import load_review

    summary, disagreements = agreement(load_review(first), load_review(second))
    (run_dir / "agreement.json").write_text(json.dumps(summary, indent=2) + "\n", "utf-8")
    fields = [
        "case_id",
        "first_correct",
        "second_correct",
        "first_supported",
        "second_supported",
        "first_notes",
        "second_notes",
    ]
    with (run_dir / "disagreements.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(disagreements)
    return summary
