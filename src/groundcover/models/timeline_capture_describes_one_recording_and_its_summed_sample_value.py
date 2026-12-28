from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue")


@_attrs_define
class TimelineCaptureDescribesOneRecordingAndItsSummedSampleValue:
    """
    Attributes:
        container (str | Unset):
        end_ns (str | Unset):
        id (str | Unset):
        pod (str | Unset):
        start_ns (str | Unset):
        unit (str | Unset):
        value (float | Unset):
    """

    container: str | Unset = UNSET
    end_ns: str | Unset = UNSET
    id: str | Unset = UNSET
    pod: str | Unset = UNSET
    start_ns: str | Unset = UNSET
    unit: str | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        container = self.container

        end_ns = self.end_ns

        id = self.id

        pod = self.pod

        start_ns = self.start_ns

        unit = self.unit

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if container is not UNSET:
            field_dict["container"] = container
        if end_ns is not UNSET:
            field_dict["endNs"] = end_ns
        if id is not UNSET:
            field_dict["id"] = id
        if pod is not UNSET:
            field_dict["pod"] = pod
        if start_ns is not UNSET:
            field_dict["startNs"] = start_ns
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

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
        container = d.pop("container", UNSET)

        end_ns = d.pop("endNs", UNSET)

        id = d.pop("id", UNSET)

        pod = d.pop("pod", UNSET)

        start_ns = d.pop("startNs", UNSET)

        unit = d.pop("unit", UNSET)

        value = d.pop("value", UNSET)

        timeline_capture_describes_one_recording_and_its_summed_sample_value = cls(
            container=container,
            end_ns=end_ns,
            id=id,
            pod=pod,
            start_ns=start_ns,
            unit=unit,
            value=value,
        )

        timeline_capture_describes_one_recording_and_its_summed_sample_value.additional_properties = d
        return timeline_capture_describes_one_recording_and_its_summed_sample_value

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
