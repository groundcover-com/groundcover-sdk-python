from __future__ import annotations

from enum import Enum


class SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason(str, Enum):
    EXPIRED = "expired"
    NO_RECORDING = "no_recording"
    WEB_ONLY = "web_only"

    def __str__(self) -> str:
        return str(self.value)
