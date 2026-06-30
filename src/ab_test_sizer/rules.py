from __future__ import annotations

from ab_test_sizer.models import Rule

PROJECT_NAME = 'ab-test-sizer'
SUMMARY = 'Audit experiment plans for underpowered A/B tests and weak guardrails.'
SAMPLE_RISK = 'traffic 100 baseline 5% mde 1% guardrail none runtime unknown'
SAMPLE_CLEAN = 'traffic 50000 baseline 5% mde 10% guardrail latency,p95 runtime 14d'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='tiny-traffic',
        severity='high',
        pattern='\\btraffic\\s*(100|[1-9][0-9])\\b',
        message='traffic looks too small for an experiment',
        recommendation='Estimate sample size before launch.',
    ),
    Rule(
        code='missing-guardrail',
        severity='medium',
        pattern='\\bguardrail\\s*(none|missing|null)\\b',
        message='guardrail metrics are missing',
        recommendation='Add latency, cost, safety, or churn guardrails.',
    ),
    Rule(
        code='unknown-runtime',
        severity='low',
        pattern='\\bruntime\\s*(unknown|missing|null)\\b',
        message='experiment duration is unknown',
        recommendation='Declare planned runtime and stopping rule.',
    ),
)
