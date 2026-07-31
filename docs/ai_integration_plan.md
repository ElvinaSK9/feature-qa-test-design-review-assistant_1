# Future AI Integration Plan

The current project is intentionally rule-based and simple.

Later, AI can be added as an optional reviewer when a company or user has approved API keys.

## Possible Providers

- Claude
- OpenAI / Codex-related workflow
- OpenRouter
- internal company LLM gateway

## Safe Design

Do not send NDA data to an external AI provider unless your company allows it.

Recommended approach:

1. Keep rule-based review as the default.
2. Add AI only as an optional second opinion.
3. Read provider name and API key from environment variables.
4. Do not store prompts, responses, or secrets in Git.
5. Allow local/offline rule-based review to work without AI.

## Extension Point

Code placeholder:

```text
qa_test_design_reviewer/ai_reviewer.py
```

Future adapters can implement:

```python
class ClaudeReviewer(AIReviewer):
    def review(self, review_result):
        ...
```

The rule-based report should remain readable even when AI is disabled.

