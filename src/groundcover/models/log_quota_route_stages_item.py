from __future__ import annotations

from enum import Enum


class LogQuotaRouteStagesItem(str, Enum):
    BLOCKED = "blocked"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
