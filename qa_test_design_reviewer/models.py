from dataclasses import dataclass
from dataclasses import field


@dataclass(frozen=True)
class TestCase:
    __test__ = False

    case_id: str
    title: str
    case_type: str = ""
    priority: str = ""
    preconditions: str = ""
    test_data: str = ""
    steps: list[str] = field(default_factory=list)
    expected_result: str = ""
    raw_text: str = ""


@dataclass(frozen=True)
class CoverageItem:
    area: str
    category: str
    status: str
    severity: str
    evidence: str
    recommendation: str


@dataclass(frozen=True)
class Finding:
    case_id: str
    severity: str
    title: str
    recommendation: str


@dataclass(frozen=True)
class RequiredCheck:
    name: str
    keywords: list[str]
    recommendation: str
    category: str = "Must Have"
    severity: str = "High"


@dataclass(frozen=True)
class RequiredCheckResult:
    name: str
    category: str
    status: str
    severity: str
    evidence: str
    recommendation: str


@dataclass(frozen=True)
class ReviewResult:
    feature_name: str
    review_status: str
    total_cases: int
    business_logic: str
    coverage_items: list[CoverageItem]
    required_check_results: list[RequiredCheckResult]
    findings: list[Finding]
    recommendations: list[str]
