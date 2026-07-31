from qa_test_design_reviewer.models import TestCase
from qa_test_design_reviewer.review_rules import review_test_design


def test_review_finds_missing_coverage_and_weak_cases():
    requirement = "# Login Feature\nUser can log in with email and password."
    cases = [
        TestCase(
            case_id="TC-001",
            title="Check login",
            expected_result="Works",
            raw_text="Check login with valid user.",
        )
    ]

    review = review_test_design(requirement, cases)
    finding_titles = {finding.title for finding in review.findings}
    missing_areas = {item.area for item in review.coverage_items if item.status == "Missing"}

    assert review.total_cases == 1
    assert review.review_status == "Not ready"
    assert "Test case has no clear steps" in finding_titles
    assert "Expected result is too generic" in finding_titles
    assert "Negative validation" in missing_areas
    assert len(missing_areas) > 3


def test_review_rewards_stronger_test_design():
    requirement = "# Login Feature\nUser can log in and log out."
    cases = [
        TestCase(
            case_id="TC-001",
            title="Open login page",
            case_type="Smoke",
            priority="High",
            test_data="Existing user.",
            steps=["Open application.", "Navigate to Login page."],
            expected_result="Login page is opened and required fields are visible.",
            raw_text="open page smoke",
        ),
        TestCase(
            case_id="TC-002",
            title="Submit empty required fields",
            case_type="Negative",
            priority="High",
            test_data="Empty email and password.",
            steps=["Leave fields empty.", "Click Submit."],
            expected_result="Required field validation messages are shown.",
            raw_text="empty required validation error",
        ),
        TestCase(
            case_id="TC-003",
            title="Session after logout",
            case_type="Security",
            priority="High",
            test_data="Valid user account.",
            steps=["Login.", "Logout.", "Open private page."],
            expected_result="Private page is not visible after logout.",
            raw_text="logout session security",
        ),
    ]

    review = review_test_design(requirement, cases, business_logic="Locked users cannot login.")

    assert review.total_cases == 3
    assert review.business_logic == "Locked users cannot login."
    assert any("login features" in item.lower() for item in review.recommendations)


def test_review_status_is_needs_improvement_when_should_have_is_missing():
    requirement = "# Login Feature"
    cases = [
        TestCase(
            case_id="TC-001",
            title="Open login page with valid user and submit empty required fields",
            case_type="Smoke",
            priority="High",
            test_data="Valid user and empty password.",
            steps=["Open Login page.", "Click Submit."],
            expected_result="Required field validation message is shown.",
            raw_text="open page smoke valid submit empty required validation",
        )
    ]

    review = review_test_design(requirement, cases)

    assert review.review_status in ["Needs improvement", "Not ready"]
