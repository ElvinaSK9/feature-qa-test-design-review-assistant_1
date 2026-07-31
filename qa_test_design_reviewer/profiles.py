from pathlib import Path

from qa_test_design_reviewer.custom_requirements import load_required_checks
from qa_test_design_reviewer.models import RequiredCheck


PROFILES_DIR = Path(__file__).resolve().parents[1] / "profiles"


def load_profile_checks(profile_name: str | None):
    if not profile_name:
        return []

    profile_path = PROFILES_DIR / f"{profile_name}.json"
    if not profile_path.exists():
        available_profiles = ", ".join(path.stem for path in sorted(PROFILES_DIR.glob("*.json")))
        raise ValueError(f"Unknown profile {profile_name!r}. Available profiles: {available_profiles}")

    return load_required_checks(str(profile_path))

