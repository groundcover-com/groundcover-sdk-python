from __future__ import annotations

from enum import Enum


class LogQuotaSettingsRequestInterval(str, Enum):
    DAY = "day"
    HOUR = "hour"

    def __str__(self) -> str:
        return str(self.value)
