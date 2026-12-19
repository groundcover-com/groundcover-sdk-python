from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_velocity_with_labels import MetricVelocityWithLabels


T = TypeVar("T", bound="NodesUsageMonthlyAvgResponse")


@_attrs_define
class NodesUsageMonthlyAvgResponse:
    """
    Attributes:
        avg_usage (list[MetricVelocityWithLabels] | Unset):
    """

    avg_usage: list[MetricVelocityWithLabels] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg_usage: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.avg_usage, Unset):
            avg_usage = []
            for avg_usage_item_data in self.avg_usage:
                avg_usage_item = avg_usage_item_data.to_dict()
                avg_usage.append(avg_usage_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg_usage is not UNSET:
            field_dict["avgUsage"] = avg_usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_velocity_with_labels import MetricVelocityWithLabels

        d = dict(src_dict)
        _avg_usage = d.pop("avgUsage", UNSET)
        avg_usage: list[MetricVelocityWithLabels] | Unset = UNSET
        if _avg_usage is not UNSET:
            avg_usage = []
            for avg_usage_item_data in _avg_usage:
                avg_usage_item = MetricVelocityWithLabels.from_dict(avg_usage_item_data)

                avg_usage.append(avg_usage_item)

        nodes_usage_monthly_avg_response = cls(
            avg_usage=avg_usage,
        )

        nodes_usage_monthly_avg_response.additional_properties = d
        return nodes_usage_monthly_avg_response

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
