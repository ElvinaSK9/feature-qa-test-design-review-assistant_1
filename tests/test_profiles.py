from qa_test_design_reviewer.profiles import load_profile_checks


def test_load_login_profile_checks():
    checks = load_profile_checks("login")
    names = {check.name for check in checks}

    assert "Invalid password" in names
    assert "Locked or disabled user" in names

