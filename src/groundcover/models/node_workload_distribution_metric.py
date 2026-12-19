from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_velocity_with_labels import MetricVelocityWithLabels


T = TypeVar("T", bound="NodeWorkloadDistributionMetric")


@_attrs_define
class NodeWorkloadDistributionMetric:
    """
    Attributes:
        resource (str | Unset):
        velocities (list[MetricVelocityWithLabels] | Unset):
    """

    resource: str | Unset = UNSET
    velocities: list[MetricVelocityWithLabels] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource = self.resource

        velocities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.velocities, Unset):
            velocities = []
            for velocities_item_data in self.velocities:
                velocities_item = velocities_item_data.to_dict()
                velocities.append(velocities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if resource is not UNSET:
            field_dict["resource"] = resource
        if velocities is not UNSET:
            field_dict["velocities"] = velocities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_velocity_with_labels import MetricVelocityWithLabels

        d = dict(src_dict)
        resource = d.pop("resource", UNSET)

        _velocities = d.pop("velocities", UNSET)
        velocities: list[MetricVelocityWithLabels] | Unset = UNSET
        if _velocities is not UNSET:
            velocities = []
            for velocities_item_data in _velocities:
                velocities_item = MetricVelocityWithLabels.from_dict(velocities_item_data)

                velocities.append(velocities_item)

        node_workload_distribution_metric = cls(
            resource=resource,
            velocities=velocities,
        )

        node_workload_distribution_metric.additional_properties = d
        return node_workload_distribution_metric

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
