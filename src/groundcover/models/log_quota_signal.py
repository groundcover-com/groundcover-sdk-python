from __future__ import annotations

from enum import Enum


class LogQuotaSignal(str, Enum):
    LOGS = "logs"

    def __str__(self) -> str:
        return str(self.value)
