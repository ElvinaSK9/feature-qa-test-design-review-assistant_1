from dataclasses import dataclass

from qa_test_design_reviewer.models import ReviewResult


@dataclass(frozen=True)
class AIReviewSettings:
    provider: str = "disabled"
    api_key_env: str = ""
    model: str = ""


class AIReviewer:
    def review(self, review_result: ReviewResult):
        raise NotImplementedError


class DisabledAIReviewer(AIReviewer):
    def review(self, review_result: ReviewResult):
        return []


def create_ai_reviewer(settings: AIReviewSettings) -> AIReviewer:
    if settings.provider == "disabled":
        return DisabledAIReviewer()

    raise NotImplementedError(
        "AI provider is not implemented yet. Add a provider adapter here later."
    )

