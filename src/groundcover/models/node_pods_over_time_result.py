from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_velocity_with_labels import MetricVelocityWithLabels


T = TypeVar("T", bound="NodePodsOverTimeResult")


@_attrs_define
class NodePodsOverTimeResult:
    """
    Attributes:
        allocatable (list[MetricVelocityWithLabels] | Unset):
        capacity (list[MetricVelocityWithLabels] | Unset):
        running (list[MetricVelocityWithLabels] | Unset):
    """

    allocatable: list[MetricVelocityWithLabels] | Unset = UNSET
    capacity: list[MetricVelocityWithLabels] | Unset = UNSET
    running: list[MetricVelocityWithLabels] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allocatable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allocatable, Unset):
            allocatable = []
            for allocatable_item_data in self.allocatable:
                allocatable_item = allocatable_item_data.to_dict()
                allocatable.append(allocatable_item)

        capacity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.capacity, Unset):
            capacity = []
            for capacity_item_data in self.capacity:
                capacity_item = capacity_item_data.to_dict()
                capacity.append(capacity_item)

        running: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.running, Unset):
            running = []
            for running_item_data in self.running:
                running_item = running_item_data.to_dict()
                running.append(running_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allocatable is not UNSET:
            field_dict["allocatable"] = allocatable
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if running is not UNSET:
            field_dict["running"] = running

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_velocity_with_labels import MetricVelocityWithLabels

        d = dict(src_dict)
        _allocatable = d.pop("allocatable", UNSET)
        allocatable: list[MetricVelocityWithLabels] | Unset = UNSET
        if _allocatable is not UNSET:
            allocatable = []
            for allocatable_item_data in _allocatable:
                allocatable_item = MetricVelocityWithLabels.from_dict(allocatable_item_data)

                allocatable.append(allocatable_item)

        _capacity = d.pop("capacity", UNSET)
        capacity: list[MetricVelocityWithLabels] | Unset = UNSET
        if _capacity is not UNSET:
            capacity = []
            for capacity_item_data in _capacity:
                capacity_item = MetricVelocityWithLabels.from_dict(capacity_item_data)

                capacity.append(capacity_item)

        _running = d.pop("running", UNSET)
        running: list[MetricVelocityWithLabels] | Unset = UNSET
        if _running is not UNSET:
            running = []
            for running_item_data in _running:
                running_item = MetricVelocityWithLabels.from_dict(running_item_data)

                running.append(running_item)

        node_pods_over_time_result = cls(
            allocatable=allocatable,
            capacity=capacity,
            running=running,
        )

        node_pods_over_time_result.additional_properties = d
        return node_pods_over_time_result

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
