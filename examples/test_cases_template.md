# Test Cases Template

Use this format when you want the review tool to understand your test cases well.

## Recommended Full Format

### TC-001: Short test case title

**Type:** Functional  
**Priority:** High

**Preconditions:**  
Describe what must be ready before the test starts.

**Test Data:**  
Add exact data if the test needs it.

Example:

- Email: qa.user@example.com
- Password: QaPassword123!
- User role: Customer

**Steps:**

1. Open the page or feature.
2. Perform the first user action.
3. Perform the next user action.
4. Submit, save, search, delete, or complete the flow.

**Expected Result:**  
Describe the exact visible result, saved data, message, redirect, or system behavior.


### TC-002: Negative validation example

**Type:** Negative  
**Priority:** High

**Preconditions:**  
User is on the feature page.

**Test Data:**  
Required field is empty.

**Steps:**

1. Leave the required field empty.
2. Fill all other fields with valid data.
3. Click Submit.

**Expected Result:**  
The required field validation message is shown. Data is not saved.


### TC-003: Boundary value example

**Type:** Boundary  
**Priority:** Medium

**Preconditions:**  
User is on the feature page.

**Test Data:**  
Text value that is one character longer than the allowed limit.

**Steps:**

1. Enter a value above the maximum allowed length.
2. Click Submit.

**Expected Result:**  
The value is rejected. A clear validation message is shown. Page layout is not broken.


## Minimal Table Format

The tool can read this, but it gives less useful review because steps and test data are missing.

| ID | Test Case | Expected Result |
| --- | --- | --- |
| TC-001 | Verify login with valid credentials | User is redirected to dashboard |
| TC-002 | Verify invalid password | Error message is shown |


## Checklist Format

The tool can read this too, but it will probably report missing steps, expected result, test data, type, and priority.

- Check login with valid credentials
- Check login with invalid password
- Check empty required fields
- Check very long email value


## CSV Format From Excel, Jira, Xray, Zephyr, Qase, or TestRail

Save or export test cases as `.csv`.

Recommended columns:

```csv
id,title,type,priority,preconditions,test_data,steps,expected_result
TC-001,Login with valid user,Functional,High,User exists,Email and password,"1. Open Login page
2. Submit valid credentials",User is redirected to dashboard.
```

Supported column names:

- `id`, `case_id`, or `key`
- `title`, `test_case`, `summary`, or `name`
- `type` or `test_type`
- `priority`
- `preconditions` or `precondition`
- `test_data` or `data`
- `steps`, `test_steps`, or `action`
- `expected_result`, `expected`, or `expected_results`
