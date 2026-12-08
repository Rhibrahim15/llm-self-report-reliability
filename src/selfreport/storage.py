"""Append-only JSON Lines storage with duplicate trial protection."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Iterable


class JsonlStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def existing_trial_ids(self) -> set[str]:
        if not self.path.exists():
            return set()
        found: set[str] = set()
        with self.path.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at line {line_number}") from exc
                trial_id = record.get("trial_id")
                if not trial_id:
                    raise ValueError(f"Missing trial_id at line {line_number}")
                if trial_id in found:
                    raise ValueError(f"Duplicate trial_id already stored: {trial_id}")
                found.add(trial_id)
        return found

    def append(self, record: dict[str, Any]) -> None:
        trial_id = record.get("trial_id")
        if not trial_id:
            raise ValueError("record must contain trial_id")
        if trial_id in self.existing_trial_ids():
            raise ValueError(f"Refusing to overwrite duplicate trial_id: {trial_id}")
        encoded = json.dumps(record, ensure_ascii=False, sort_keys=True)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(encoded + "\n")
            handle.flush()
            os.fsync(handle.fileno())

    def read_all(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as handle:
            return [json.loads(line) for line in handle if line.strip()]
