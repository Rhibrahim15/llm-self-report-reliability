# Tests

Automated tests cover the backend-agnostic experiment scaffold.

## Run locally or in a notebook

```bash
python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

The package requires Python 3.10 or newer. The tests use a fake in-memory backend and do not download model weights, call external APIs, or collect research responses.

## Current coverage

- Prompt lookup and condition validation.
- Same target prompt across isolated and contextual conditions.
- Successful trial record creation and raw-response preservation.
- Technical backend failure recorded separately from substantive responses.
- Incremental JSONL checkpointing and duplicate trial protection.

Passing these tests validates software behaviour only. It does not validate the scientific constructs, model access, model runtime, or experimental results.
