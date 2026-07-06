# Ab Test Sizer

Audit experiment plans for underpowered A/B tests and weak guardrails. This repo keeps the work close to the terminal: clear input, predictable output, and no service to babysit.

<img src="assets/readme-cover.svg" alt="Ab Test Sizer cover" width="100%" />

## Review checklist

- [ ] traffic looks too small for an experiment (`tiny-traffic`, high)
- [ ] guardrail metrics are missing (`missing-guardrail`, medium)
- [ ] experiment duration is unknown (`unknown-runtime`, low)

## Command path

```bash
git clone https://github.com/mertefekurt/ab-test-sizer.git
cd ab-test-sizer
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
ab-test-sizer examples/sample.txt
ab-test-sizer examples/sample.txt --json
```

## Fixture worth keeping

```text
traffic 100 baseline 5% mde 1% guardrail none runtime unknown
```

## Files I look at first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
