from __future__ import annotations

from enum import Enum


class SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule(str, Enum):
    NON_NEGATIVE = "non_negative"
    ONE_OF = "one_of"
    ORDER = "order"
    REQUIRED = "required"
    SESSION_SPAN_TOO_LONG = "session_span_too_long"
    WINDOW_PAST_SESSION_END = "window_past_session_end"

    def __str__(self) -> str:
        return str(self.value)
