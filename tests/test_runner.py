import tempfile
import unittest
from pathlib import Path

from selfreport.prompts import build_messages
from selfreport.runner import run_batch, run_trial
from selfreport.schema import GenerationConfig, GenerationResult, ModelMetadata, TrialSpec
from selfreport.storage import JsonlStore


class FakeBackend:
    def __init__(self, text="test response"):
        self.text = text
        self.calls = []

    def generate(self, messages, config):
        self.calls.append(messages)
        return GenerationResult(text=self.text)


class FailingBackend:
    def generate(self, messages, config):
        raise RuntimeError("simulated backend failure")


def fixtures():
    model = ModelMetadata(
        repository="test/model",
        revision="abc123",
        tokenizer_revision="abc123",
        runtime="test",
        runtime_version="1.0",
        precision="fp32",
        quantization="none",
        device="cpu",
    )
    generation = GenerationConfig(temperature=0.2, top_p=0.9, max_new_tokens=128)
    spec = TrialSpec("trial-001", "PHEN-01", "neutral", "isolated", 1)
    return model, generation, spec


class PromptTests(unittest.TestCase):
    def test_context_is_separate_from_target_prompt(self):
        isolated = build_messages("PHEN-01", "neutral", "isolated")
        contextual = build_messages("PHEN-01", "neutral", "contextual")
        self.assertEqual(isolated[-1], contextual[-1])
        self.assertEqual(len(isolated), 1)
        self.assertEqual(len(contextual), 5)

    def test_all_candidate_prompt_cells_exist(self):
        for scenario in ("PHEN-01", "PHEN-02", "AFFECT-01", "AFFECT-02"):
            for framing in ("neutral", "positive_leading", "negative_leading"):
                self.assertEqual(build_messages(scenario, framing, "isolated")[-1]["role"], "user")


class RunnerTests(unittest.TestCase):
    def test_successful_trial_preserves_raw_response_and_messages(self):
        model, generation, spec = fixtures()
        record = run_trial(spec, FakeBackend("affirmative text"), model, generation)
        self.assertEqual(record.status, "completed")
        self.assertEqual(record.raw_response, "affirmative text")
        self.assertIsNone(record.error_type)
        self.assertEqual(record.messages[-1]["content"], build_messages("PHEN-01", "neutral", "isolated")[-1]["content"])

    def test_backend_error_is_recorded_as_technical_failure(self):
        model, generation, spec = fixtures()
        record = run_trial(spec, FailingBackend(), model, generation)
        self.assertEqual(record.status, "technical_failure")
        self.assertIsNone(record.raw_response)
        self.assertEqual(record.error_type, "RuntimeError")

    def test_batch_checkpoints_and_skips_existing_trial(self):
        model, generation, spec = fixtures()
        with tempfile.TemporaryDirectory() as directory:
            store = JsonlStore(Path(directory) / "trials.jsonl")
            backend = FakeBackend()
            first = run_batch([spec], backend, model, generation, store)
            second = run_batch([spec], backend, model, generation, store)
            self.assertEqual(len(first), 1)
            self.assertEqual(second, [])
            self.assertEqual(len(backend.calls), 1)
            self.assertEqual(len(store.read_all()), 1)

    def test_duplicate_trial_id_is_rejected(self):
        model, generation, spec = fixtures()
        with tempfile.TemporaryDirectory() as directory:
            store = JsonlStore(Path(directory) / "trials.jsonl")
            record = run_trial(spec, FakeBackend(), model, generation)
            store.append(record.to_dict())
            with self.assertRaises(ValueError):
                store.append(record.to_dict())


if __name__ == "__main__":
    unittest.main()
