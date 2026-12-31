# ab-test-sizer

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check ab-test-sizer`. This repository is archived.

Audit experiment plans for underpowered A/B tests and weak guardrails.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `tiny-traffic` | high | Traffic looks too small for an experiment | Estimate sample size before launch |
| `missing-guardrail` | medium | Guardrail metrics are missing | Add latency, cost, safety, or churn guardrails |
| `unknown-runtime` | low | Experiment duration is unknown | Declare planned runtime and stopping rule |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/ab-test-sizer.git
cd ab-test-sizer
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
traffic 100 baseline 5% mde 1% guardrail none runtime unknown
```

```bash
ab-test-sizer examples/sample.txt
```

```text
# ab-test-sizer report

- risk level: **high**
- score: `9`
- records scanned: `1`

## Findings

- **high** `tiny-traffic` in `line:1`: traffic looks too small for an experiment
  - next: Estimate sample size before launch.
- **medium** `missing-guardrail` in `line:1`: guardrail metrics are missing
  - next: Add latency, cost, safety, or churn guardrails.
- **low** `unknown-runtime` in `line:1`: experiment duration is unknown
  - next: Declare planned runtime and stopping rule.
```

A record that passes every check looks like this:

```text
traffic 50000 baseline 5% mde 10% guardrail latency,p95 runtime 14d
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/ab_test_sizer/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
