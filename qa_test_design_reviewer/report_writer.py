import csv
from pathlib import Path

from qa_test_design_reviewer.models import ReviewResult


def write_markdown_report(review: ReviewResult, output_path: str):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_markdown_report(review))


def build_markdown_report(review: ReviewResult):
    coverage_rows = "\n".join(
        f"| {item.area} | {item.category} | {item.status} | {item.severity} | {item.evidence} | {item.recommendation} |"
        for item in review.coverage_items
    )

    finding_rows = "\n".join(
        f"| {finding.case_id} | {finding.severity} | {finding.title} | {finding.recommendation} |"
        for finding in review.findings
    )
    if not finding_rows:
        finding_rows = "| - | - | No findings | Test design looks clear for the selected rules. |"

    recommendation_items = "\n".join(f"- {item}" for item in review.recommendations)
    if not recommendation_items:
        recommendation_items = "- No additional recommendations."

    required_check_section = build_required_check_section(review)
    business_logic_section = build_business_logic_section(review)

    return f"""# QA Test Design Review Report

## Summary

| Field | Value |
| --- | --- |
| Feature | {review.feature_name} |
| Review status | {review.review_status} |
| Test cases found | {review.total_cases} |

## Coverage Matrix

| Area | Category | Status | Severity | Evidence | Recommendation |
| --- | --- | --- | --- | --- | --- |
{coverage_rows}

{required_check_section}

{business_logic_section}

## Findings

| Test Case | Severity | Finding | Recommendation |
| --- | --- | --- | --- |
{finding_rows}

## Recommendations

{recommendation_items}
"""


def build_required_check_section(review: ReviewResult):
    if not review.required_check_results:
        return """## User Required Checks

No user required checks were provided.
"""

    rows = "\n".join(
        f"| {item.name} | {item.category} | {item.status} | {item.severity} | {item.evidence} | {item.recommendation} |"
        for item in review.required_check_results
    )

    return f"""## User Required Checks

| Required Check | Category | Status | Severity | Evidence | Recommendation |
| --- | --- | --- | --- | --- | --- |
{rows}
"""


def build_business_logic_section(review: ReviewResult):
    if not review.business_logic:
        return """## Business Logic

No business logic file was provided.
"""

    return f"""## Business Logic

{review.business_logic}
"""


def write_review_csv(review: ReviewResult, output_path: str):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=["section", "item", "status", "severity", "evidence", "recommendation"],
        )
        writer.writeheader()

        writer.writerow(
            {
                "section": "Summary",
                "item": "Feature",
                "status": review.feature_name,
                "severity": "",
                "evidence": "",
                "recommendation": "",
            }
        )
        writer.writerow(
            {
                "section": "Summary",
                "item": "Test cases found",
                "status": review.total_cases,
                "severity": "",
                "evidence": "",
                "recommendation": "",
            }
        )
        writer.writerow(
            {
                "section": "Summary",
                "item": "Review status",
                "status": review.review_status,
                "severity": "",
                "evidence": "",
                "recommendation": "",
            }
        )

        for item in review.coverage_items:
            writer.writerow(
                {
                    "section": "Coverage",
                    "item": item.area,
                    "status": item.status,
                    "severity": item.severity,
                    "evidence": item.evidence,
                    "recommendation": item.recommendation,
                }
            )

        for item in review.required_check_results:
            writer.writerow(
                {
                    "section": "User Required Checks",
                    "item": item.name,
                    "status": item.status,
                    "severity": item.severity,
                    "evidence": item.evidence,
                    "recommendation": item.recommendation,
                }
            )

        for finding in review.findings:
            writer.writerow(
                {
                    "section": "Findings",
                    "item": finding.case_id,
                    "status": finding.severity,
                    "severity": finding.severity,
                    "evidence": finding.title,
                    "recommendation": finding.recommendation,
                }
            )

        if not review.findings:
            writer.writerow(
                {
                    "section": "Findings",
                    "item": "-",
                    "status": "-",
                    "severity": "-",
                    "evidence": "No findings",
                    "recommendation": "Test design looks clear for the selected rules.",
                }
            )

        for recommendation in review.recommendations:
            writer.writerow(
                {
                    "section": "Recommendations",
                    "item": recommendation,
                    "status": "",
                    "severity": "",
                    "evidence": "",
                    "recommendation": recommendation,
                }
            )

        if review.business_logic:
            writer.writerow(
                {
                    "section": "Business Logic",
                    "item": "Business logic notes",
                    "status": "",
                    "severity": "",
                    "evidence": review.business_logic,
                    "recommendation": "",
                }
            )
