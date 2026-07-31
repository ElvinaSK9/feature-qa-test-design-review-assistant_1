### TC-001: Open login page

**Type:** Smoke  
**Priority:** High

**Preconditions:**  
Application is available.

**Test Data:**  
Existing test user.

**Steps:**

1. Open the application.
2. Navigate to Login page.

**Expected Result:**  
Login page is opened. Email field, password field, and submit button are visible.


### TC-002: Login with valid credentials

**Type:** Functional  
**Priority:** High

**Preconditions:**  
User has an active account.

**Test Data:**  
Email: qa.user@example.com  
Password: QaPassword123!

**Steps:**

1. Open Login page.
2. Enter valid email.
3. Enter valid password.
4. Click Submit.

**Expected Result:**  
User is redirected to the account dashboard.


### TC-003: Submit empty login form

**Type:** Negative  
**Priority:** High

**Preconditions:**  
User is on Login page.

**Test Data:**  
Empty email and password.

**Steps:**

1. Leave email empty.
2. Leave password empty.
3. Click Submit.

**Expected Result:**  
Required field validation messages are shown. User stays on Login page.


### TC-004: Invalid password

**Type:** Negative  
**Priority:** High

**Preconditions:**  
User has an active account.

**Test Data:**  
Email: qa.user@example.com  
Password: wrong-password

**Steps:**

1. Open Login page.
2. Enter valid email.
3. Enter invalid password.
4. Click Submit.

**Expected Result:**  
User sees an invalid credentials message and is not logged in.


### TC-005: Very long email value

**Type:** Boundary  
**Priority:** Medium

**Preconditions:**  
User is on Login page.

**Test Data:**  
Email with more than 255 characters.

**Steps:**

1. Open Login page.
2. Enter a very long email value.
3. Enter any password.
4. Click Submit.

**Expected Result:**  
Application shows a clear validation message and does not break the layout.


### TC-006: Password field masks input

**Type:** UI  
**Priority:** Medium

**Preconditions:**  
User is on Login page.

**Test Data:**  
Password: QaPassword123!

**Steps:**

1. Enter password into the password field.

**Expected Result:**  
Password characters are masked.

