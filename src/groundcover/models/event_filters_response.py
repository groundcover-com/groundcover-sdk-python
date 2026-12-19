from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.generic_filters_item import GenericFiltersItem


T = TypeVar("T", bound="EventFiltersResponse")


@_attrs_define
class EventFiltersResponse:
    """
    Attributes:
        cluster (list[GenericFiltersItem] | Unset):
        instance (list[GenericFiltersItem] | Unset):
        namespace (list[GenericFiltersItem] | Unset):
        object_kind (list[GenericFiltersItem] | Unset):
        reason (list[GenericFiltersItem] | Unset):
        type_ (list[GenericFiltersItem] | Unset):
        workload (list[GenericFiltersItem] | Unset):
    """

    cluster: list[GenericFiltersItem] | Unset = UNSET
    instance: list[GenericFiltersItem] | Unset = UNSET
    namespace: list[GenericFiltersItem] | Unset = UNSET
    object_kind: list[GenericFiltersItem] | Unset = UNSET
    reason: list[GenericFiltersItem] | Unset = UNSET
    type_: list[GenericFiltersItem] | Unset = UNSET
    workload: list[GenericFiltersItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster, Unset):
            cluster = []
            for cluster_item_data in self.cluster:
                cluster_item = cluster_item_data.to_dict()
                cluster.append(cluster_item)

        instance: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instance, Unset):
            instance = []
            for instance_item_data in self.instance:
                instance_item = instance_item_data.to_dict()
                instance.append(instance_item)

        namespace: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.namespace, Unset):
            namespace = []
            for namespace_item_data in self.namespace:
                namespace_item = namespace_item_data.to_dict()
                namespace.append(namespace_item)

        object_kind: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.object_kind, Unset):
            object_kind = []
            for object_kind_item_data in self.object_kind:
                object_kind_item = object_kind_item_data.to_dict()
                object_kind.append(object_kind_item)

        reason: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = []
            for reason_item_data in self.reason:
                reason_item = reason_item_data.to_dict()
                reason.append(reason_item)

        type_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = []
            for type_item_data in self.type_:
                type_item = type_item_data.to_dict()
                type_.append(type_item)

        workload: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.workload, Unset):
            workload = []
            for workload_item_data in self.workload:
                workload_item = workload_item_data.to_dict()
                workload.append(workload_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if instance is not UNSET:
            field_dict["instance"] = instance
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if object_kind is not UNSET:
            field_dict["object_kind"] = object_kind
        if reason is not UNSET:
            field_dict["reason"] = reason
        if type_ is not UNSET:
            field_dict["type"] = type_
        if workload is not UNSET:
            field_dict["workload"] = workload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_filters_item import GenericFiltersItem

        d = dict(src_dict)
        _cluster = d.pop("cluster", UNSET)
        cluster: list[GenericFiltersItem] | Unset = UNSET
        if _cluster is not UNSET:
            cluster = []
            for cluster_item_data in _cluster:
                cluster_item = GenericFiltersItem.from_dict(cluster_item_data)

                cluster.append(cluster_item)

        _instance = d.pop("instance", UNSET)
        instance: list[GenericFiltersItem] | Unset = UNSET
        if _instance is not UNSET:
            instance = []
            for instance_item_data in _instance:
                instance_item = GenericFiltersItem.from_dict(instance_item_data)

                instance.append(instance_item)

        _namespace = d.pop("namespace", UNSET)
        namespace: list[GenericFiltersItem] | Unset = UNSET
        if _namespace is not UNSET:
            namespace = []
            for namespace_item_data in _namespace:
                namespace_item = GenericFiltersItem.from_dict(namespace_item_data)

                namespace.append(namespace_item)

        _object_kind = d.pop("object_kind", UNSET)
        object_kind: list[GenericFiltersItem] | Unset = UNSET
        if _object_kind is not UNSET:
            object_kind = []
            for object_kind_item_data in _object_kind:
                object_kind_item = GenericFiltersItem.from_dict(object_kind_item_data)

                object_kind.append(object_kind_item)

        _reason = d.pop("reason", UNSET)
        reason: list[GenericFiltersItem] | Unset = UNSET
        if _reason is not UNSET:
            reason = []
            for reason_item_data in _reason:
                reason_item = GenericFiltersItem.from_dict(reason_item_data)

                reason.append(reason_item)

        _type_ = d.pop("type", UNSET)
        type_: list[GenericFiltersItem] | Unset = UNSET
        if _type_ is not UNSET:
            type_ = []
            for type_item_data in _type_:
                type_item = GenericFiltersItem.from_dict(type_item_data)

                type_.append(type_item)

        _workload = d.pop("workload", UNSET)
        workload: list[GenericFiltersItem] | Unset = UNSET
        if _workload is not UNSET:
            workload = []
            for workload_item_data in _workload:
                workload_item = GenericFiltersItem.from_dict(workload_item_data)

                workload.append(workload_item)

        event_filters_response = cls(
            cluster=cluster,
            instance=instance,
            namespace=namespace,
            object_kind=object_kind,
            reason=reason,
            type_=type_,
            workload=workload,
        )

        event_filters_response.additional_properties = d
        return event_filters_response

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
