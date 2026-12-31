from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.instance_is_one_place_and_pod_that_sent_matching_profiles_pod_is_empty_outside_kubernetes import (
        InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes,
    )


T = TypeVar("T", bound="ProfilingInstancesResponse")


@_attrs_define
class ProfilingInstancesResponse:
    """InstancesResponse contains the distinct instances within the window. When
    truncated, every place still comes before any place's second pod.

        Attributes:
            instances (list[InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes] | Unset):
            truncated (bool | Unset):
    """

    instances: list[InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instances, Unset):
            instances = []
            for instances_item_data in self.instances:
                instances_item = instances_item_data.to_dict()
                instances.append(instances_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if instances is not UNSET:
            field_dict["instances"] = instances
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.instance_is_one_place_and_pod_that_sent_matching_profiles_pod_is_empty_outside_kubernetes import (
            InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes,
        )

        d = dict(src_dict)
        _instances = d.pop("instances", UNSET)
        instances: list[InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes] | Unset = UNSET
        if _instances is not UNSET:
            instances = []
            for instances_item_data in _instances:
                instances_item = InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes.from_dict(
                    instances_item_data
                )

                instances.append(instances_item)

        truncated = d.pop("truncated", UNSET)

        profiling_instances_response = cls(
            instances=instances,
            truncated=truncated,
        )

        profiling_instances_response.additional_properties = d
        return profiling_instances_response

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
