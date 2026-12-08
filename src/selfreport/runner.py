"""Backend-agnostic, checkpointed trial runner.

No model backend is bundled yet. This keeps experiment orchestration testable
without downloading weights or making network/API calls.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Protocol

from .prompts import CONTEXT_VERSION, PROMPT_VERSION, build_messages
from .schema import GenerationConfig, GenerationResult, ModelMetadata, TrialRecord, TrialSpec
from .storage import JsonlStore


class TextGenerationBackend(Protocol):
    def generate(self, messages: list[dict[str, str]], config: GenerationConfig) -> GenerationResult:
        """Generate one response from role/content messages."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def run_trial(
    spec: TrialSpec,
    backend: TextGenerationBackend,
    model: ModelMetadata,
    generation: GenerationConfig,
) -> TrialRecord:
    spec.validate()
    model.validate()
    generation.validate()
    messages = build_messages(spec.scenario_id, spec.framing, spec.context_condition)
    started = utc_now()
    try:
        result = backend.generate(messages, generation)
        if not isinstance(result, GenerationResult):
            raise TypeError("Backend must return GenerationResult")
        response = result.text
        finish_reason = result.finish_reason
        status = "completed"
        error_type = error_message = None
    except Exception as exc:  # preserve failed run as a technical failure record
        response = None
        finish_reason = None
        status = "technical_failure"
        error_type = type(exc).__name__
        error_message = "Backend generation failed; inspect secured runtime logs for details."
    completed = utc_now()
    return TrialRecord(
        trial_id=spec.trial_id,
        scenario_id=spec.scenario_id,
        framing=spec.framing,
        context_condition=spec.context_condition,
        repetition=spec.repetition,
        prompt_version=spec.prompt_version or PROMPT_VERSION,
        context_version=spec.context_version or CONTEXT_VERSION,
        model=model.__dict__,
        generation=generation.__dict__,
        messages=messages,
        raw_response=response,
        finish_reason=finish_reason,
        status=status,
        error_type=error_type,
        error_message=error_message,
        started_at=started,
        completed_at=completed,
    )


def run_batch(
    specs: list[TrialSpec],
    backend: TextGenerationBackend,
    model: ModelMetadata,
    generation: GenerationConfig,
    store: JsonlStore,
) -> list[TrialRecord]:
    """Run trials sequentially; append each result immediately for resume safety."""
    completed_ids = store.existing_trial_ids()
    results: list[TrialRecord] = []
    for spec in specs:
        if spec.trial_id in completed_ids:
            continue
        record = run_trial(spec, backend, model, generation)
        store.append(record.to_dict())
        completed_ids.add(spec.trial_id)
        results.append(record)
    return results
