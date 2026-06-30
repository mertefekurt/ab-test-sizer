# ab-test-sizer

**Checklist.** Audit experiment plans for underpowered A/B tests and weak guardrails.

## Before You Run

Prompt and product experiments are often launched without enough traffic or guardrails. This CLI checks experiment plans for obvious issues.

## Run

`ab-test-sizer` accepts A/B test plan text or experiment config in text, JSON, JSONL, or CSV form.

## Review

```bash
python -m pip install -e ".[dev]"
ab-test-sizer examples/sample.txt
ab-test-sizer examples/sample.txt --json --fail-on medium
```

## Automate

| Rule | Severity | Meaning |
|---|---:|---|
| `tiny-traffic` | high | traffic looks too small for an experiment |
| `missing-guardrail` | medium | guardrail metrics are missing |
| `unknown-runtime` | low | experiment duration is unknown |

## Trust Boundaries

```bash
ruff check .
pytest
python -m ab_test_sizer --help
```

License: MIT

### Example Input

```text
traffic 100 baseline 5% mde 1% guardrail none runtime unknown
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the ab-test-sizer policy surface explicit.
