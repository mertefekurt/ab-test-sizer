# Ab Test Sizer

![Ab Test Sizer cover](assets/readme-cover.svg)

Ab Test Sizer is meant for quick pull-request checks around experiment planning. It favors explicit rules over a bulky dashboard.

## Repo landmarks

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
```

## What gets flagged

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `tiny-traffic` | high | traffic looks too small for an experiment | Estimate sample size before launch. |
| `missing-guardrail` | medium | guardrail metrics are missing | Add latency, cost, safety, or churn guardrails. |
| `unknown-runtime` | low | experiment duration is unknown | Declare planned runtime and stopping rule. |

## Policy flow

![Workflow diagram](assets/readme-diagram.svg)

## Try the fixture

```bash
git clone https://github.com/mertefekurt/ab-test-sizer.git
cd ab-test-sizer
python -m pip install -e ".[dev]"
ab-test-sizer examples/sample.txt
```
