from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_velocity_with_labels import MetricVelocityWithLabels


T = TypeVar("T", bound="MonitorInstanceTimelineResponse")


@_attrs_define
class MonitorInstanceTimelineResponse:
    """
    Attributes:
        resource (str | Unset):
        results (MetricVelocityWithLabels | Unset):
    """

    resource: str | Unset = UNSET
    results: MetricVelocityWithLabels | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource = self.resource

        results: dict[str, Any] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = self.results.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if resource is not UNSET:
            field_dict["resource"] = resource
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_velocity_with_labels import MetricVelocityWithLabels

        d = dict(src_dict)
        resource = d.pop("resource", UNSET)

        _results = d.pop("results", UNSET)
        results: MetricVelocityWithLabels | Unset
        if isinstance(_results, Unset) or _results is None:
            results = UNSET
        else:
            results = MetricVelocityWithLabels.from_dict(_results)

        monitor_instance_timeline_response = cls(
            resource=resource,
            results=results,
        )

        monitor_instance_timeline_response.additional_properties = d
        return monitor_instance_timeline_response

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
