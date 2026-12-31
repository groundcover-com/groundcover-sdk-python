from __future__ import annotations

from enum import Enum


class LogQuotaGroupStatusStage(str, Enum):
    BLOCKED = "blocked"
    LIMIT_REACHED = "limit_reached"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
