from __future__ import annotations

from enum import Enum


class LogQuotaUnit(str, Enum):
    BYTES = "bytes"
    COUNT = "count"

    def __str__(self) -> str:
        return str(self.value)
