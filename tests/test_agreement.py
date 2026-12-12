import json

import pytest
from openpyxl import Workbook, load_workbook

from ops_assistant.evaluation.agreement import (
    agreement,
    cohen_kappa,
    sample_ids,
    write_second_review,
)
from ops_assistant.evaluation.review import COLUMNS, ReviewMark


def test_kappa_matches_a_worked_example():
    # 50 items: both "yes" 20, both "no" 15, yes/no 5, no/yes 10.
    # Observed 0.70; chance (25*30 + 25*20) / 2500 = 0.50; kappa = 0.40.
    first = ["yes"] * 20 + ["no"] * 15 + ["yes"] * 5 + ["no"] * 10
    second = ["yes"] * 20 + ["no"] * 15 + ["no"] * 5 + ["yes"] * 10
    assert cohen_kappa(first, second) == pytest.approx(0.40)
    assert cohen_kappa(["yes", "yes"], ["yes", "yes"]) is None


def test_sample_is_repeatable_and_inside_the_set():
    ids = [f"P{i:03d}" for i in range(1, 201)]
    first = sample_ids(ids, 50)
    assert first == sample_ids(list(reversed(ids)), 50)
    assert len(first) == 50 and set(first) <= set(ids)
    assert first != sample_ids(ids, 50, seed=1)


def test_agreement_counts_only_cases_both_marked():
    mark = ReviewMark
    first = {
        "P001": mark("yes", "yes", ""),
        "P002": mark("no", "na", "wrong"),
        "P003": mark("yes", "yes", ""),
    }
    second = {
        "P001": mark("yes", "yes", ""),
        "P002": mark("partly", "na", "half"),
        "P004": mark("yes", "yes", ""),
    }
    summary, rows = agreement(first, second)
    assert summary["cases_compared"] == 2
    assert summary["correct"]["agree"] == 1
    assert summary["supported"]["share"] == 1.0
    assert [r["case_id"] for r in rows] == ["P002"]


def test_second_review_keeps_the_sample_with_empty_marks(tmp_path):
    book = Workbook()
    sheet = book.active
    sheet.title = "Review"
    headers = [h for h, _ in COLUMNS]
    sheet.append(headers)
    for i in range(1, 11):
        row = {h: "" for h in headers}
        row.update(Case=f"P{i:03d}", Question=f"q{i}")
        row.update({"Correct?": "yes", "Supported?": "yes"})
        sheet.append([row[h] for h in headers])
    book.save(tmp_path / "review.xlsx")

    target = write_second_review(tmp_path, n=4)
    kept = load_workbook(target)["Review"]
    cases = [kept.cell(r, 1).value for r in range(2, kept.max_row + 1)]
    assert cases == sample_ids([f"P{i:03d}" for i in range(1, 11)], 4)
    correct_column = headers.index("Correct?") + 1
    assert all(kept.cell(r, correct_column).value is None for r in range(2, kept.max_row + 1))
    recorded = json.loads((tmp_path / "review_second_sample.json").read_text())
    assert recorded["cases"] == cases and recorded["n"] == 4
