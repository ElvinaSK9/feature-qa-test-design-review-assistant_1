from qa_test_design_reviewer.custom_requirements import load_required_checks
from qa_test_design_reviewer.models import RequiredCheck
from qa_test_design_reviewer.models import TestCase
from qa_test_design_reviewer.review_rules import review_test_design


def test_load_required_checks_from_json(tmp_path):
    config_path = tmp_path / "review_requirements.json"
    config_path.write_text(
        """
{
  "required_checks": [
    {
      "name": "Locked user cannot login",
      "keywords": ["locked", "blocked"],
      "recommendation": "Add locked user test."
    }
  ]
}
"""
    )

    checks = load_required_checks(str(config_path))

    assert len(checks) == 1
    assert checks[0].name == "Locked user cannot login"
    assert checks[0].keywords == ["locked", "blocked"]
    assert checks[0].category == "Must Have"
    assert checks[0].severity == "High"


def test_review_reports_missing_user_required_check():
    cases = [
        TestCase(
            case_id="TC-001",
            title="Login with valid user",
            case_type="Functional",
            priority="High",
            steps=["Open Login page.", "Submit valid credentials."],
            expected_result="User is redirected to dashboard.",
            raw_text="valid login",
        )
    ]
    required_checks = [
        RequiredCheck(
            name="Locked user cannot login",
            keywords=["locked", "blocked"],
            recommendation="Add locked user test.",
        )
    ]

    review = review_test_design("# Login Feature", cases, required_checks)

    assert review.required_check_results[0].status == "Missing"
    assert review.required_check_results[0].severity == "High"
    assert "Add locked user test." in review.recommendations
