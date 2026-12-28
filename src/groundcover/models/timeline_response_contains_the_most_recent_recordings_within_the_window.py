from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.timeline_capture_describes_one_recording_and_its_summed_sample_value import (
        TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue,
    )


T = TypeVar("T", bound="TimelineResponseContainsTheMostRecentRecordingsWithinTheWindow")


@_attrs_define
class TimelineResponseContainsTheMostRecentRecordingsWithinTheWindow:
    """
    Attributes:
        captures (list[TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue] | Unset):
        truncated (bool | Unset):
    """

    captures: list[TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        captures: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.captures, Unset):
            captures = []
            for captures_item_data in self.captures:
                captures_item = captures_item_data.to_dict()
                captures.append(captures_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if captures is not UNSET:
            field_dict["captures"] = captures
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.timeline_capture_describes_one_recording_and_its_summed_sample_value import (
            TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue,
        )

        d = dict(src_dict)
        _captures = d.pop("captures", UNSET)
        captures: list[TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue] | Unset = UNSET
        if _captures is not UNSET:
            captures = []
            for captures_item_data in _captures:
                captures_item = TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue.from_dict(
                    captures_item_data
                )

                captures.append(captures_item)

        truncated = d.pop("truncated", UNSET)

        timeline_response_contains_the_most_recent_recordings_within_the_window = cls(
            captures=captures,
            truncated=truncated,
        )

        timeline_response_contains_the_most_recent_recordings_within_the_window.additional_properties = d
        return timeline_response_contains_the_most_recent_recordings_within_the_window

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
