# QA Test Design Review Assistant

Beginner-friendly Python tool that reviews test cases before a release.

It does not generate test cases instead of a QA engineer. It checks whether your existing test design looks complete, readable, and risk-aware.

## What It Does

You provide:

- a requirement or feature description;
- optional business logic notes;
- your test cases or checklist.
- optional user-required checks.

The tool creates a simple review report:

- review status: `Ready for review`, `Needs improvement`, or `Not ready`;
- covered and missing QA areas;
- Must Have, Should Have, and Nice To Have categories;
- severity for missing coverage and findings;
- weak test cases;
- missing test data;
- too generic expected results;
- practical recommendations.
- user-required checks that are still missing.

## Why This Is Useful

Manual QA engineers often write test cases and then ask:

> Did I miss negative, boundary, security, accessibility, or error handling checks?

This tool helps with that self-review before sending test design to a lead, team, or test management system.

## Project Structure

```text
qa-test-design-review-assistant/
  qa_test_design_reviewer/
    cli.py
    models.py
    parser.py
    report_writer.py
    review_rules.py
  examples/
    login_requirement.md
    login_test_cases.md
    test_cases_template.md
  reports/
    .gitkeep
  tests/
  requirements.txt
  pytest.ini
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Demo Review

```bash
python -m qa_test_design_reviewer.cli demo
```

This command uses files from `examples/` and creates:

```text
reports/login_review.md
reports/login_review.csv
```

## Run Review For Your Files

Use this template for your test case file:

```text
examples/test_cases_template.md
```

You can use Markdown or CSV. If your test cases are in Excel, Jira, Xray, Zephyr, Qase, or TestRail, export or save them as `.csv`.

CSV example:

```text
examples/login_test_cases.csv
examples/jira_xray_export.csv
examples/zephyr_export.csv
```

Run with CSV input:

```bash
python -m qa_test_design_reviewer.cli review \
  --requirement examples/login_requirement.md \
  --business-logic examples/login_business_logic.md \
  --test-cases examples/login_test_cases.csv \
  --profile login \
  --review-config examples/login_review_requirements.json \
  --output reports/login_csv_input_review.md \
  --csv-output reports/login_csv_input_review.csv
```

```bash
python -m qa_test_design_reviewer.cli review \
  --requirement local/my_requirement.md \
  --business-logic local/my_business_logic.md \
  --test-cases local/my_test_cases.md \
  --profile login \
  --review-config local/my_required_checks.json \
  --output reports/my_review.md \
  --csv-output reports/my_review.csv
```

Open:

```text
reports/my_review.md
reports/my_review.csv
```

## Add Business Logic

Create a Markdown file with business rules that matter for the feature:

```markdown
# Login Business Logic

- Locked users must not be able to login.
- Error message should not reveal whether email or password is wrong.
- After logout, private pages should not be visible.
```

Pass it with:

```bash
--business-logic local/my_business_logic.md
```

The content will be included in Markdown and CSV reports.

## Use a Feature Profile

Profiles add feature-specific required checks.

Available examples:

```text
login
payment
search
```

Example:

```bash
--profile payment
```

## Add Your Own Required Checks

Create a JSON file with checks that are important for your project or feature:

```json
{
  "required_checks": [
    {
      "name": "Locked user cannot login",
      "keywords": ["locked", "blocked", "disabled"],
      "recommendation": "Add a test case for a locked, blocked, or disabled user account."
    },
    {
      "name": "SQL injection-like input",
      "keywords": ["sql", "' or '1'='1", "injection"],
      "recommendation": "Add a basic SQL injection-like input check for login fields."
    }
  ]
}
```

Run review with this file:

```bash
python -m qa_test_design_reviewer.cli review \
  --requirement examples/login_requirement.md \
  --business-logic examples/login_business_logic.md \
  --test-cases examples/login_test_cases.md \
  --profile login \
  --review-config examples/login_review_requirements.json \
  --output reports/login_review.md \
  --csv-output reports/login_review.csv
```

The report will include a separate `User Required Checks` section.
CSV report columns:

```text
section,item,status,severity,evidence,recommendation
```

## Run Tests

```bash
pytest
```

## How To Use On a Real Project

1. Export or copy your requirement into a local Markdown file.
2. Export or copy your test cases into a local Markdown file.
3. Run the review command.
4. Check missing areas and weak cases.
5. Update your test design.
6. Run the review again.

For NDA projects, keep local requirement and test case files outside Git or add them to `.gitignore`.

More details:

```text
docs/real_project_usage.md
```

## What This Tool Is Not

- It is not a replacement for QA thinking.
- It does not generate full test cases automatically.
- It does not understand all business rules.
- It gives review hints, not final truth.

## Good GitHub Description

> A simple Python assistant that reviews QA test design for missing coverage areas, weak expected results, missing test data, and checklist-like test cases.
