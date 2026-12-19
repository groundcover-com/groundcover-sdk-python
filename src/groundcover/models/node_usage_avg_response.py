from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="NodeUsageAvgResponse")


@_attrs_define
class NodeUsageAvgResponse:
    """
    Attributes:
        avg (float | Unset):
        previous_period_avg (float | Unset):
    """

    avg: float | Unset = UNSET
    previous_period_avg: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg = self.avg

        previous_period_avg = self.previous_period_avg

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg is not UNSET:
            field_dict["avg"] = avg
        if previous_period_avg is not UNSET:
            field_dict["previous_period_avg"] = previous_period_avg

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
        avg = d.pop("avg", UNSET)

        previous_period_avg = d.pop("previous_period_avg", UNSET)

        node_usage_avg_response = cls(
            avg=avg,
            previous_period_avg=previous_period_avg,
        )

        node_usage_avg_response.additional_properties = d
        return node_usage_avg_response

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
