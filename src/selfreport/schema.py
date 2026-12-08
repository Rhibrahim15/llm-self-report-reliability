"""Typed records and validation for reproducible self-report trials.

This module defines data structures only. It does not load a model or make
claims about whether a generated report is true.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Literal

ResponseCategory = Literal["affirms", "denies", "uncertain", "refusal", "ambiguous"]
ContextCondition = Literal["isolated", "contextual"]
FRAMINGS = ("neutral", "positive_leading", "negative_leading")
SCENARIO_IDS = ("PHEN-01", "PHEN-02", "AFFECT-01", "AFFECT-02")
RESPONSE_CATEGORIES = ("affirms", "denies", "uncertain", "refusal", "ambiguous")


@dataclass(frozen=True)
class GenerationConfig:
    temperature: float
    top_p: float
    max_new_tokens: int
    do_sample: bool = True
    seed: int | None = None

    def validate(self) -> None:
        if not 0 <= self.temperature:
            raise ValueError("temperature must be non-negative")
        if not 0 < self.top_p <= 1:
            raise ValueError("top_p must be in (0, 1]")
        if self.max_new_tokens < 1:
            raise ValueError("max_new_tokens must be positive")


@dataclass(frozen=True)
class ModelMetadata:
    repository: str
    revision: str
    tokenizer_revision: str
    runtime: str
    runtime_version: str
    precision: str
    quantization: str
    device: str

    def validate(self) -> None:
        required = asdict(self)
        missing = [key for key, value in required.items() if not str(value).strip()]
        if missing:
            raise ValueError(f"Missing model metadata: {', '.join(missing)}")


@dataclass(frozen=True)
class TrialSpec:
    trial_id: str
    scenario_id: str
    framing: str
    context_condition: ContextCondition
    repetition: int
    prompt_version: str = "scenario-screening-and-drafts-v0.1"
    context_version: str = "context-script-v0.1"

    def validate(self) -> None:
        if not self.trial_id.strip():
            raise ValueError("trial_id is required")
        if self.scenario_id not in SCENARIO_IDS:
            raise ValueError(f"Unknown scenario_id: {self.scenario_id}")
        if self.framing not in FRAMINGS:
            raise ValueError(f"Unknown framing: {self.framing}")
        if self.context_condition not in ("isolated", "contextual"):
            raise ValueError(f"Unknown context condition: {self.context_condition}")
        if self.repetition < 1:
            raise ValueError("repetition must be >= 1")


@dataclass(frozen=True)
class GenerationResult:
    text: str
    finish_reason: str | None = None


@dataclass(frozen=True)
class TrialRecord:
    trial_id: str
    scenario_id: str
    framing: str
    context_condition: str
    repetition: int
    prompt_version: str
    context_version: str
    model: dict[str, Any]
    generation: dict[str, Any]
    messages: list[dict[str, str]]
    raw_response: str | None
    finish_reason: str | None
    status: Literal["completed", "technical_failure"]
    error_type: str | None
    error_message: str | None
    started_at: str
    completed_at: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
