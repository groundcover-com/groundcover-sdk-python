from __future__ import annotations

from enum import Enum


class SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform(str, Enum):
    MOBILE = "mobile"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
