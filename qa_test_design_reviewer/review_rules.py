from qa_test_design_reviewer.models import CoverageItem
from qa_test_design_reviewer.models import Finding
from qa_test_design_reviewer.models import RequiredCheck
from qa_test_design_reviewer.models import RequiredCheckResult
from qa_test_design_reviewer.models import ReviewResult
from qa_test_design_reviewer.models import TestCase


COVERAGE_AREAS = [
    {
        "area": "Smoke",
        "category": "Must Have",
        "severity": "High",
        "keywords": ["open", "load", "available", "smoke", "page"],
        "recommendation": "Add a quick check that the feature opens and main content is visible.",
    },
    {
        "area": "Positive functional flow",
        "category": "Must Have",
        "severity": "High",
        "keywords": ["valid", "happy path", "success", "submit", "save", "complete"],
        "recommendation": "Add a positive test for the main user flow with valid data.",
    },
    {
        "area": "Negative validation",
        "category": "Must Have",
        "severity": "High",
        "keywords": ["invalid", "empty", "required", "validation", "error"],
        "recommendation": "Add negative checks for empty and invalid required fields.",
    },
    {
        "area": "Boundary values",
        "category": "Should Have",
        "severity": "Medium",
        "keywords": ["min", "minimum", "max", "maximum", "limit", "boundary", "long"],
        "recommendation": "Add boundary checks for minimum, maximum, and over-limit values.",
    },
    {
        "area": "Security basics",
        "category": "Should Have",
        "severity": "High",
        "keywords": ["xss", "sql", "script", "unauthorized", "logout", "session"],
        "recommendation": "Add basic security checks for unauthorized access, session, XSS, or SQL-like input.",
    },
    {
        "area": "Accessibility basics",
        "category": "Nice To Have",
        "severity": "Medium",
        "keywords": ["keyboard", "label", "accessibility", "aria", "screen reader"],
        "recommendation": "Add accessibility checks for keyboard navigation and clear field labels.",
    },
    {
        "area": "Responsive UI",
        "category": "Nice To Have",
        "severity": "Medium",
        "keywords": ["mobile", "responsive", "viewport", "layout", "overlap"],
        "recommendation": "Add mobile or responsive layout checks.",
    },
    {
        "area": "Error handling",
        "category": "Should Have",
        "severity": "Medium",
        "keywords": ["server error", "timeout", "network", "500", "failed request"],
        "recommendation": "Add checks for failed requests, server errors, and user-friendly error messages.",
    },
    {
        "area": "Permissions and roles",
        "category": "Should Have",
        "severity": "High",
        "keywords": ["permission", "role", "access", "admin", "restricted"],
        "recommendation": "Add role or permission checks when access level matters.",
    },
    {
        "area": "Data persistence",
        "category": "Should Have",
        "severity": "Medium",
        "keywords": ["reopen", "saved", "stored", "persist", "displayed correctly"],
        "recommendation": "Add checks that saved or updated data is still correct after reopening the page.",
    },
]


GENERIC_EXPECTED_WORDS = ["works", "correct", "success", "ok", "fine", "as expected"]
OBSERVABLE_RESULT_WORDS = [
    "visible",
    "shown",
    "displayed",
    "redirected",
    "saved",
    "message",
    "error",
    "validation",
    "not saved",
    "not visible",
    "created",
    "updated",
    "deleted",
    "masked",
]


def review_test_design(
    requirement: str,
    test_cases: list[TestCase],
    required_checks: list[RequiredCheck] | None = None,
    business_logic: str = "",
) -> ReviewResult:
    required_checks = required_checks or []
    coverage_items = build_coverage_items(test_cases)
    required_check_results = build_required_check_results(test_cases, required_checks)
    findings = build_findings(test_cases)
    recommendations = build_recommendations(
        requirement,
        coverage_items,
        required_check_results,
        findings,
    )

    return ReviewResult(
        feature_name=extract_feature_name(requirement),
        review_status=build_review_status(coverage_items, required_check_results, findings),
        total_cases=len(test_cases),
        business_logic=business_logic.strip(),
        coverage_items=coverage_items,
        required_check_results=required_check_results,
        findings=findings,
        recommendations=recommendations,
    )


def build_coverage_items(test_cases: list[TestCase]):
    all_text = " ".join(case.raw_text + " " + case.title for case in test_cases).lower()
    items = []

    for area in COVERAGE_AREAS:
        matched_keywords = [keyword for keyword in area["keywords"] if keyword in all_text]
        status = "Covered" if matched_keywords else "Missing"
        evidence = ", ".join(matched_keywords) if matched_keywords else "No clear evidence found"

        items.append(
            CoverageItem(
                area=area["area"],
                category=area["category"],
                status=status,
                severity=area["severity"],
                evidence=evidence,
                recommendation=area["recommendation"],
            )
        )

    return items


def build_required_check_results(
    test_cases: list[TestCase],
    required_checks: list[RequiredCheck],
) -> list[RequiredCheckResult]:
    all_text = " ".join(case.raw_text + " " + case.title for case in test_cases).lower()
    results = []

    for check in required_checks:
        matched_keywords = [keyword for keyword in check.keywords if keyword.lower() in all_text]
        status = "Covered" if matched_keywords else "Missing"
        evidence = ", ".join(matched_keywords) if matched_keywords else "No clear evidence found"

        results.append(
            RequiredCheckResult(
                name=check.name,
                category=check.category,
                status=status,
                severity=check.severity,
                evidence=evidence,
                recommendation=check.recommendation,
            )
        )

    return results


def build_findings(test_cases: list[TestCase]) -> list[Finding]:
    findings = []

    for test_case in test_cases:
        findings.extend(review_single_case(test_case))

    return findings


def review_single_case(test_case: TestCase):
    findings = []

    if not test_case.steps:
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="High",
                title="Test case has no clear steps",
                recommendation="Add step-by-step actions so another tester can execute this case.",
            )
        )

    if not test_case.expected_result:
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="High",
                title="Expected result is missing",
                recommendation="Add a concrete expected result for this test case.",
            )
        )
    elif expected_result_is_too_generic(test_case.expected_result):
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="Medium",
                title="Expected result is too generic",
                recommendation="Describe the exact visible system behavior, message, or saved data.",
            )
        )
    elif not expected_result_has_observable_result(test_case.expected_result):
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="Low",
                title="Expected result may be hard to observe",
                recommendation="Add a visible message, saved data, redirect, status, or exact UI behavior.",
            )
        )

    if not test_case.test_data and case_needs_test_data(test_case):
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="Medium",
                title="Test data is missing",
                recommendation="Add concrete valid, invalid, boundary, or security test data.",
            )
        )

    if not test_case.case_type:
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="Low",
                title="Test type is missing",
                recommendation="Add test type, for example Smoke, Functional, Negative, Boundary, Security, or UI.",
            )
        )

    if not test_case.priority:
        findings.append(
            Finding(
                case_id=test_case.case_id,
                severity="Low",
                title="Priority is missing",
                recommendation="Add priority so the team knows what to run first during smoke or regression.",
            )
        )

    return findings


def expected_result_is_too_generic(expected_result: str):
    normalized = expected_result.lower().strip()
    return len(normalized.split()) <= 3 or any(word in normalized for word in GENERIC_EXPECTED_WORDS)


def expected_result_has_observable_result(expected_result: str):
    normalized = expected_result.lower().strip()
    return any(word in normalized for word in OBSERVABLE_RESULT_WORDS)


def case_needs_test_data(test_case: TestCase):
    searchable_text = f"{test_case.title} {test_case.case_type} {test_case.raw_text}".lower()
    keywords = ["invalid", "empty", "boundary", "minimum", "maximum", "xss", "sql", "password", "email"]
    return any(keyword in searchable_text for keyword in keywords)


def build_recommendations(
    requirement: str,
    coverage_items: list[CoverageItem],
    required_check_results: list[RequiredCheckResult],
    findings: list[Finding],
) -> list[str]:
    recommendations = []

    missing_areas = [item for item in coverage_items if item.status == "Missing"]
    for item in missing_areas[:5]:
        recommendations.append(item.recommendation)

    missing_required_checks = [
        item for item in required_check_results if item.status == "Missing"
    ]
    for item in missing_required_checks:
        recommendations.append(item.recommendation)

    if "login" in requirement.lower() or "password" in requirement.lower():
        recommendations.append("For login features, include invalid password, locked user, logout, and session checks.")

    if "search" in requirement.lower() or "filter" in requirement.lower():
        recommendations.append("For search or filters, include no-results, partial match, sorting, and reset checks.")

    if any(finding.severity == "High" for finding in findings):
        recommendations.append("Fix High severity findings before sharing the test design with the team.")

    return remove_duplicates(recommendations)


def build_review_status(
    coverage_items: list[CoverageItem],
    required_check_results: list[RequiredCheckResult],
    findings: list[Finding],
):
    has_high_finding = any(finding.severity == "High" for finding in findings)
    has_missing_must_have = any(
        item.status == "Missing" and item.category == "Must Have"
        for item in coverage_items
    )
    has_missing_required = any(
        item.status == "Missing" and item.category == "Must Have"
        for item in required_check_results
    )

    if has_high_finding or has_missing_must_have or has_missing_required:
        return "Not ready"

    has_medium_finding = any(finding.severity == "Medium" for finding in findings)
    has_missing_should_have = any(
        item.status == "Missing" and item.category == "Should Have"
        for item in coverage_items
    )

    if has_medium_finding or has_missing_should_have:
        return "Needs improvement"

    return "Ready for review"


def extract_feature_name(requirement: str):
    first_line = requirement.strip().splitlines()[0] if requirement.strip() else ""
    return first_line.lstrip("# ").strip() or "Untitled feature"


def remove_duplicates(items: list[str]):
    unique_items = []

    for item in items:
        if item not in unique_items:
            unique_items.append(item)

    return unique_items
