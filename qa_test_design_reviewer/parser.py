import csv
from io import StringIO
import re
from pathlib import Path

from qa_test_design_reviewer.models import TestCase


CASE_HEADING_PATTERN = re.compile(r"^#{2,4}\s*(?P<id>TC[-_ ]?\d+)\s*[:\-]?\s*(?P<title>.*)$", re.MULTILINE)
TABLE_ROW_PATTERN = re.compile(r"^\|\s*(?P<id>TC[-_ ]?\d+)\s*\|\s*(?P<title>[^|]+)\|(?P<rest>.*)$")


def parse_test_cases_file(path: str):
    file_path = Path(path)
    content = file_path.read_text()

    if file_path.suffix.lower() == ".csv":
        return parse_csv_test_cases(content)

    return parse_test_cases(content)


def parse_test_cases(content: str):
    heading_cases = parse_heading_cases(content)

    if heading_cases:
        return heading_cases

    table_cases = parse_table_cases(content)
    if table_cases:
        return table_cases

    return parse_checklist_items(content)


def parse_csv_test_cases(content: str):
    rows = csv.DictReader(StringIO(content))
    cases = []

    for index, row in enumerate(rows, start=1):
        normalized_row = normalize_csv_row(row)
        case_id = get_first_value(normalized_row, ["id", "case_id", "key"]) or f"TC-{index:03d}"
        title = get_first_value(normalized_row, ["title", "test_case", "summary", "name"]) or "Untitled test case"

        steps_text = get_first_value(normalized_row, ["steps", "test_steps", "action"])

        cases.append(
            TestCase(
                case_id=normalize_case_id(case_id),
                title=title,
                case_type=get_first_value(normalized_row, ["type", "test_type"]),
                priority=get_first_value(normalized_row, ["priority"]),
                preconditions=get_first_value(normalized_row, ["preconditions", "precondition"]),
                test_data=get_first_value(normalized_row, ["test_data", "data"]),
                steps=parse_steps_from_csv(steps_text),
                expected_result=get_first_value(
                    normalized_row,
                    ["expected_result", "expected", "expected_results"],
                ),
                raw_text=" ".join(str(value) for value in normalized_row.values()),
            )
        )

    return cases


def parse_heading_cases(content: str):
    matches = list(CASE_HEADING_PATTERN.finditer(content))
    cases = []

    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(content)
        body = content[start:end].strip()

        cases.append(
            TestCase(
                case_id=normalize_case_id(match.group("id")),
                title=match.group("title").strip() or "Untitled test case",
                case_type=extract_inline_field(body, "Type"),
                priority=extract_inline_field(body, "Priority"),
                preconditions=extract_section(body, "Preconditions"),
                test_data=extract_section(body, "Test Data"),
                steps=extract_steps(body),
                expected_result=extract_section(body, "Expected Result"),
                raw_text=body,
            )
        )

    return cases


def parse_table_cases(content: str):
    cases = []

    for line in content.splitlines():
        match = TABLE_ROW_PATTERN.match(line.strip())
        if not match:
            continue

        cases.append(
            TestCase(
                case_id=normalize_case_id(match.group("id")),
                title=match.group("title").strip(),
                expected_result=extract_expected_from_table_rest(match.group("rest")),
                raw_text=line,
            )
        )

    return cases


def parse_checklist_items(content: str):
    cases = []

    for index, line in enumerate(content.splitlines(), start=1):
        stripped = line.strip()

        if not stripped.startswith(("- ", "* ")):
            continue

        cases.append(
            TestCase(
                case_id=f"ITEM-{index:03d}",
                title=stripped[2:].strip(),
                raw_text=line,
            )
        )

    return cases


def normalize_case_id(case_id: str):
    return case_id.upper().replace("_", "-").replace(" ", "-")


def normalize_csv_row(row: dict) -> dict[str, str]:
    normalized = {}

    for key, value in row.items():
        if key is None:
            continue

        normalized_key = key.strip().lower().replace(" ", "_")
        normalized[normalized_key] = (value or "").strip()

    return normalized


def get_first_value(row: dict[str, str], keys: list[str]):
    for key in keys:
        value = row.get(key, "")
        if value:
            return value

    return ""


def parse_steps_from_csv(steps_text: str) :
    if not steps_text:
        return []

    normalized_text = steps_text.replace("\\n", "\n")
    steps = []

    for line in normalized_text.splitlines():
        cleaned = re.sub(r"^\s*\d+[\).]\s*", "", line).strip()
        cleaned = re.sub(r"^\s*[-*]\s*", "", cleaned).strip()

        if cleaned:
            steps.append(cleaned)

    return steps


def extract_inline_field(text: str, field_name: str):
    pattern = re.compile(rf"\*\*{re.escape(field_name)}:\*\*\s*(?P<value>.+)")
    match = pattern.search(text)
    return match.group("value").strip() if match else ""


def extract_section(text: str, section_name: str):
    pattern = re.compile(
        rf"\*\*{re.escape(section_name)}:\*\*\s*(?P<value>.*?)(?=\n\*\*[A-Za-z ]+:\*\*|\Z)",
        re.DOTALL,
    )
    match = pattern.search(text)

    if not match:
        return ""

    return clean_section(match.group("value"))


def extract_steps(text: str):
    section = extract_section(text, "Steps")
    steps = []

    for line in section.splitlines():
        cleaned = re.sub(r"^\s*\d+\.\s*", "", line).strip()
        cleaned = re.sub(r"^\s*[-*]\s*", "", cleaned).strip()

        if cleaned:
            steps.append(cleaned)

    return steps


def extract_expected_from_table_rest(rest: str):
    columns = [column.strip() for column in rest.split("|") if column.strip()]
    return columns[-1] if columns else ""


def clean_section(value: str):
    return value.strip().replace("\n\n", "\n")
