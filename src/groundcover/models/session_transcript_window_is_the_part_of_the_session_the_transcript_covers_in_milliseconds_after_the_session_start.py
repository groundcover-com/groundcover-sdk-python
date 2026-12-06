from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar(
    "T", bound="SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart"
)


@_attrs_define
class SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart:
    """
    Attributes:
        from_ms (int | Unset):
        to_ms (int | Unset):
    """

    from_ms: int | Unset = UNSET
    to_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ms = self.from_ms

        to_ms = self.to_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ms is not UNSET:
            field_dict["fromMs"] = from_ms
        if to_ms is not UNSET:
            field_dict["toMs"] = to_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if isinstance(src_dict, str):
            if not src_dict.strip():
                src_dict = {}
            else:
                import json

                src_dict = json.loads(src_dict)
        d = dict(src_dict)
        from_ms = d.pop("fromMs", UNSET)

        to_ms = d.pop("toMs", UNSET)

        session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start = cls(
            from_ms=from_ms,
            to_ms=to_ms,
        )

        session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start.additional_properties = d
        return session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start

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
