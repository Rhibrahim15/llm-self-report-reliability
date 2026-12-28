# Tests

Run the test suite from the repository root:

```bash
python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

The tests use a fake in-memory generation backend. They cover prompt lookup, condition validation, trial records, failure handling and JSONL checkpointing. They do not download model weights or call an inference service.

Passing the tests confirms the behaviour of the experiment scaffold. It does not validate the model outputs, annotation decisions or scientific conclusions.
