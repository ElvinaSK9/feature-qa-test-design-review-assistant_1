import json
from pathlib import Path

from qa_test_design_reviewer.models import RequiredCheck


def load_required_checks(config_path: str | None):
    if not config_path:
        return []

    path = Path(config_path)
    raw_config = json.loads(path.read_text())

    return [
        RequiredCheck(
            name=item["name"],
            keywords=item.get("keywords", []),
            recommendation=item.get("recommendation", "Add this required check to the test design."),
            category=item.get("category", "Must Have"),
            severity=item.get("severity", "High"),
        )
        for item in raw_config.get("required_checks", [])
    ]
