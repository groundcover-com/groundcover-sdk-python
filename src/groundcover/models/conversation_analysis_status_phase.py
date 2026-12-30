from __future__ import annotations

from enum import Enum


class ConversationAnalysisStatusPhase(str, Enum):
    ANALYZING = "analyzing"
    COMPLETE = "complete"
    FAILED = "failed"
    RETRYING = "retrying"
    UNKNOWN = "unknown"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
