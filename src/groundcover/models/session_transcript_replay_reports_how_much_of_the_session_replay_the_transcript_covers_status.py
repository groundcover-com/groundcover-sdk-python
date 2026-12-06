from __future__ import annotations

from enum import Enum


class SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus(str, Enum):
    INCLUDED = "included"
    PARTIAL = "partial"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
