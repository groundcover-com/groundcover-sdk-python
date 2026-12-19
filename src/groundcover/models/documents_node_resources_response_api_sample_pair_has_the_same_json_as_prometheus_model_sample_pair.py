from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.k8s_node_resource_wire import K8SNodeResourceWire


T = TypeVar("T", bound="DocumentsNodeResourcesResponseApiSamplePairHasTheSameJSONAsPrometheusModelSamplePair")


@_attrs_define
class DocumentsNodeResourcesResponseApiSamplePairHasTheSameJSONAsPrometheusModelSamplePair:
    """
    Attributes:
        resources (list[K8SNodeResourceWire] | Unset):
    """

    resources: list[K8SNodeResourceWire] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if resources is not UNSET:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.k8s_node_resource_wire import K8SNodeResourceWire

        d = dict(src_dict)
        _resources = d.pop("resources", UNSET)
        resources: list[K8SNodeResourceWire] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = K8SNodeResourceWire.from_dict(resources_item_data)

                resources.append(resources_item)

        documents_node_resources_response_api_sample_pair_has_the_same_json_as_prometheus_model_sample_pair = cls(
            resources=resources,
        )

        documents_node_resources_response_api_sample_pair_has_the_same_json_as_prometheus_model_sample_pair.additional_properties = d
        return documents_node_resources_response_api_sample_pair_has_the_same_json_as_prometheus_model_sample_pair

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
