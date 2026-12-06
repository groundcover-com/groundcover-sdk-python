from __future__ import annotations

from enum import Enum


class SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource(str, Enum):
    BREADCRUMBS = "breadcrumbs"
    VELOCITY = "velocity"

    def __str__(self) -> str:
        return str(self.value)
