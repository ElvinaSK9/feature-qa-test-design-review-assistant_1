import argparse
from pathlib import Path

from qa_test_design_reviewer.custom_requirements import load_required_checks
from qa_test_design_reviewer.parser import parse_test_cases_file
from qa_test_design_reviewer.profiles import load_profile_checks
from qa_test_design_reviewer.report_writer import write_review_csv
from qa_test_design_reviewer.report_writer import write_markdown_report
from qa_test_design_reviewer.review_rules import review_test_design


def main():
    parser = argparse.ArgumentParser(description="Review QA test design.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("demo", help="Run demo review with example files.")

    review_parser = subparsers.add_parser("review", help="Review test cases.")
    review_parser.add_argument("--requirement", required=True, help="Path to requirement file.")
    review_parser.add_argument("--test-cases", required=True, help="Path to test cases file.")
    review_parser.add_argument(
        "--review-config",
        help="Optional JSON file with user required checks.",
    )
    review_parser.add_argument(
        "--profile",
        help="Optional feature profile, for example login, payment, or search.",
    )
    review_parser.add_argument(
        "--business-logic",
        help="Optional Markdown file with business logic notes.",
    )
    review_parser.add_argument("--output", required=True, help="Path to Markdown review report.")
    review_parser.add_argument("--csv-output", help="Optional path to CSV review report.")

    args = parser.parse_args()

    if args.command == "demo":
        run_review(
            "examples/login_requirement.md",
            "examples/login_test_cases.md",
            "login",
            "examples/login_review_requirements.json",
            "examples/login_business_logic.md",
            "reports/login_review.md",
            "reports/login_review.csv",
        )

    if args.command == "review":
        run_review(
            args.requirement,
            args.test_cases,
            args.profile,
            args.review_config,
            args.business_logic,
            args.output,
            args.csv_output,
        )


def run_review(
    requirement_path: str,
    test_cases_path: str,
    profile_name: str | None,
    review_config_path: str | None,
    business_logic_path: str | None,
    output_path: str,
    csv_output_path: str | None,
):
    requirement = read_text_file(requirement_path)
    business_logic = read_text_file(business_logic_path) if business_logic_path else ""
    test_cases = parse_test_cases_file(test_cases_path)
    required_checks = load_profile_checks(profile_name) + load_required_checks(review_config_path)
    review = review_test_design(requirement, test_cases, required_checks, business_logic)

    write_markdown_report(review, output_path)

    if csv_output_path:
        write_review_csv(review, csv_output_path)

    print(f"Review report saved to {output_path}")
    if csv_output_path:
        print(f"CSV report saved to {csv_output_path}")
    print(f"Test cases found: {review.total_cases}")


def read_text_file(path: str):
    return Path(path).read_text()


if __name__ == "__main__":
    main()
