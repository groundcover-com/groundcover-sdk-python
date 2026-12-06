from __future__ import annotations

from enum import Enum


class SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField(str, Enum):
    END = "end"
    PLATFORM = "platform"
    SESSIONEND = "sessionEnd"
    SESSIONID = "sessionID"
    SESSIONSTART = "sessionStart"
    START = "start"
    WINDOWFROMMS = "windowFromMs"
    WINDOWTOMS = "windowToMs"

    def __str__(self) -> str:
        return str(self.value)
