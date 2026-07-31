from qa_test_design_reviewer.parser import parse_csv_test_cases
from qa_test_design_reviewer.parser import parse_test_cases


def test_parse_heading_test_case_with_steps():
    content = """### TC-001: Login with valid user

**Type:** Functional
**Priority:** High

**Preconditions:**
User has an active account.

**Test Data:**
Email: qa@example.com

**Steps:**
1. Open Login page.
2. Enter valid credentials.

**Expected Result:**
User is redirected to dashboard.
"""

    cases = parse_test_cases(content)

    assert len(cases) == 1
    assert cases[0].case_id == "TC-001"
    assert cases[0].title == "Login with valid user"
    assert cases[0].case_type == "Functional"
    assert cases[0].priority == "High"
    assert cases[0].steps == ["Open Login page.", "Enter valid credentials."]
    assert "dashboard" in cases[0].expected_result


def test_parse_table_rows_as_checklist_like_cases():
    content = """| ID | Test Case | Expected Result |
| --- | --- | --- |
| TC-001 | Verify login page opens | Page opens |
"""

    cases = parse_test_cases(content)

    assert len(cases) == 1
    assert cases[0].case_id == "TC-001"
    assert cases[0].title == "Verify login page opens"
    assert cases[0].expected_result == "Page opens"


def test_parse_plain_checklist_items():
    content = """- Check login page
- Check invalid password
"""

    cases = parse_test_cases(content)

    assert len(cases) == 2
    assert cases[0].case_id == "ITEM-001"
    assert cases[1].title == "Check invalid password"


def test_parse_csv_test_cases_exported_from_test_management_tool():
    content = """id,title,type,priority,preconditions,test_data,steps,expected_result
TC-001,Login with valid user,Functional,High,User exists,Email and password,"1. Open Login page
2. Submit valid credentials",User is redirected to dashboard.
"""

    cases = parse_csv_test_cases(content)

    assert len(cases) == 1
    assert cases[0].case_id == "TC-001"
    assert cases[0].title == "Login with valid user"
    assert cases[0].case_type == "Functional"
    assert cases[0].priority == "High"
    assert cases[0].steps == ["Open Login page", "Submit valid credentials"]
    assert "dashboard" in cases[0].expected_result
