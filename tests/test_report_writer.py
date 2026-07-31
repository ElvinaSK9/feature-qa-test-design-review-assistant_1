import csv

from qa_test_design_reviewer.models import CoverageItem
from qa_test_design_reviewer.models import ReviewResult
from qa_test_design_reviewer.report_writer import build_markdown_report
from qa_test_design_reviewer.report_writer import write_review_csv


def test_markdown_report_does_not_show_coverage_score():
    review = ReviewResult(
        feature_name="Login Feature",
        review_status="Needs improvement",
        total_cases=1,
        business_logic="Locked users cannot login.",
        coverage_items=[
            CoverageItem("Smoke", "Must Have", "Covered", "High", "open", "No recommendation"),
        ],
        required_check_results=[],
        findings=[],
        recommendations=[],
    )

    report = build_markdown_report(review)

    assert "Coverage score" not in report
    assert "Locked users cannot login." in report


def test_write_review_csv_creates_readable_rows(tmp_path):
    output_path = tmp_path / "review.csv"
    review = ReviewResult(
        feature_name="Login Feature",
        review_status="Needs improvement",
        total_cases=1,
        business_logic="Locked users cannot login.",
        coverage_items=[
            CoverageItem("Smoke", "Must Have", "Covered", "High", "open", "No recommendation"),
        ],
        required_check_results=[],
        findings=[],
        recommendations=["Add negative checks."],
    )

    write_review_csv(review, str(output_path))

    with output_path.open() as csv_file:
        rows = list(csv.DictReader(csv_file))

    assert rows[0]["section"] == "Summary"
    assert rows[0]["status"] == "Login Feature"
    assert "severity" in rows[0]
    assert any(row["section"] == "Coverage" for row in rows)
    assert any(row["section"] == "Business Logic" for row in rows)
