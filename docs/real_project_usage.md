# Real Project Usage

This tool is useful before a test design review, sprint testing, regression planning, or release smoke preparation.

## Suggested Workflow

1. Copy the feature requirement into a local Markdown file.
2. Copy business logic into a local Markdown file if it exists.
3. Copy your test cases into Markdown or export them from Excel/Jira/TestRail as CSV.
4. Add project-specific required checks if needed.
5. Run the review command.
6. Read missing coverage areas first.
7. Fix High severity findings.
8. Add missing negative, boundary, security, accessibility, and error handling checks.
9. Run the review again.

## NDA Projects

For NDA projects, do not commit real requirements or test cases.

Recommended local folders:

```text
local/
private/
nda/
```

These folders are ignored by `.gitignore`.

Example:

```bash
python -m qa_test_design_reviewer.cli review \
  --requirement local/payment_requirement.md \
  --business-logic local/payment_business_logic.md \
  --test-cases local/payment_test_cases.csv \
  --review-config local/payment_required_checks.json \
  --output reports/payment_review.md \
  --csv-output reports/payment_review.csv
```

## Excel and Jira Format

The tool does not read `.xlsx` directly.

Use this simple workflow:

1. Export test cases from Jira, Xray, Zephyr, Qase, TestRail, or Excel as `.csv`.
2. Make sure the CSV has columns such as `id`, `title`, `type`, `priority`, `steps`, and `expected_result`.
3. Pass the CSV file to `--test-cases`.

## Project-Specific Required Checks

Use this when a feature has checks that generic rules cannot know.

Example:

```json
{
  "required_checks": [
    {
      "name": "3DS payment challenge",
      "keywords": ["3ds", "challenge", "authentication"],
      "recommendation": "Add a test case for successful and failed 3DS payment challenge."
    },
    {
      "name": "Payment retry after failure",
      "keywords": ["retry", "failed payment", "try again"],
      "recommendation": "Add a test case for payment retry after failed transaction."
    }
  ]
}
```

This is useful when a QA lead, product owner, or project checklist says that some checks are mandatory.

## When The Report Is Helpful

- before sharing test cases with a QA lead;
- before moving test cases into TestRail, Xray, Zephyr, or Qase;
- before sprint regression;
- before release smoke testing;
- when a checklist looks too short or too generic.

## Reports

The tool creates simple readable reports:

- Markdown report for reading in GitHub or PyCharm.
- CSV report for filtering in Excel, Numbers, Google Sheets, or reading as plain text.

CSV columns:

```text
section,item,status,severity,evidence,recommendation
```

The report also includes review status:

- `Ready for review`
- `Needs improvement`
- `Not ready`
