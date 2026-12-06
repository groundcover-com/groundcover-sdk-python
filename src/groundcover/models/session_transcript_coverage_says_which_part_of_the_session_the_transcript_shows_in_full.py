from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start import (
        SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart,
    )


T = TypeVar("T", bound="SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull")


@_attrs_define
class SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull:
    """
    Attributes:
        from_ms (int | Unset): FromMs and ToMs are offsets from sessionStart.
        next_ (SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart |
            Unset):
        session_duration_ms (int | Unset):
        to_ms (int | Unset):
    """

    from_ms: int | Unset = UNSET
    next_: SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart | Unset = (
        UNSET
    )
    session_duration_ms: int | Unset = UNSET
    to_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ms = self.from_ms

        next_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_, Unset):
            next_ = self.next_.to_dict()

        session_duration_ms = self.session_duration_ms

        to_ms = self.to_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ms is not UNSET:
            field_dict["fromMs"] = from_ms
        if next_ is not UNSET:
            field_dict["next"] = next_
        if session_duration_ms is not UNSET:
            field_dict["sessionDurationMs"] = session_duration_ms
        if to_ms is not UNSET:
            field_dict["toMs"] = to_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start import (
            SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart,
        )

        d = dict(src_dict)
        from_ms = d.pop("fromMs", UNSET)

        _next_ = d.pop("next", UNSET)
        next_: SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart | Unset
        if isinstance(_next_, Unset) or _next_ is None:
            next_ = UNSET
        else:
            next_ = SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart.from_dict(
                _next_
            )

        session_duration_ms = d.pop("sessionDurationMs", UNSET)

        to_ms = d.pop("toMs", UNSET)

        session_transcript_coverage_says_which_part_of_the_session_the_transcript_shows_in_full = cls(
            from_ms=from_ms,
            next_=next_,
            session_duration_ms=session_duration_ms,
            to_ms=to_ms,
        )

        session_transcript_coverage_says_which_part_of_the_session_the_transcript_shows_in_full.additional_properties = d
        return session_transcript_coverage_says_which_part_of_the_session_the_transcript_shows_in_full

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
