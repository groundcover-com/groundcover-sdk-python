from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ListResourceResponseItem")


@_attrs_define
class ListResourceResponseItem:
    """
    Attributes:
        cluster (str | Unset):
        error_rate (float | Unset):
        id (str | Unset):
        is_external (bool | Unset):
        name (str | Unset):
        namespace (str | Unset):
        p50 (float | Unset):
        p95 (float | Unset):
        requests_rate (float | Unset):
        resource_id (str | Unset):
        resource_type (str | Unset):
        role (str | Unset):
        spans (int | Unset):
        sub_type (str | Unset):
        workload_name (str | Unset):
    """

    cluster: str | Unset = UNSET
    error_rate: float | Unset = UNSET
    id: str | Unset = UNSET
    is_external: bool | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    p50: float | Unset = UNSET
    p95: float | Unset = UNSET
    requests_rate: float | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    role: str | Unset = UNSET
    spans: int | Unset = UNSET
    sub_type: str | Unset = UNSET
    workload_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        error_rate = self.error_rate

        id = self.id

        is_external = self.is_external

        name = self.name

        namespace = self.namespace

        p50 = self.p50

        p95 = self.p95

        requests_rate = self.requests_rate

        resource_id = self.resource_id

        resource_type = self.resource_type

        role = self.role

        spans = self.spans

        sub_type = self.sub_type

        workload_name = self.workload_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if error_rate is not UNSET:
            field_dict["errorRate"] = error_rate
        if id is not UNSET:
            field_dict["id"] = id
        if is_external is not UNSET:
            field_dict["isExternal"] = is_external
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if p50 is not UNSET:
            field_dict["p50"] = p50
        if p95 is not UNSET:
            field_dict["p95"] = p95
        if requests_rate is not UNSET:
            field_dict["requestsRate"] = requests_rate
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if role is not UNSET:
            field_dict["role"] = role
        if spans is not UNSET:
            field_dict["spans"] = spans
        if sub_type is not UNSET:
            field_dict["subType"] = sub_type
        if workload_name is not UNSET:
            field_dict["workloadName"] = workload_name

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
        cluster = d.pop("cluster", UNSET)

        error_rate = d.pop("errorRate", UNSET)

        id = d.pop("id", UNSET)

        is_external = d.pop("isExternal", UNSET)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        p50 = d.pop("p50", UNSET)

        p95 = d.pop("p95", UNSET)

        requests_rate = d.pop("requestsRate", UNSET)

        resource_id = d.pop("resourceId", UNSET)

        resource_type = d.pop("resourceType", UNSET)

        role = d.pop("role", UNSET)

        spans = d.pop("spans", UNSET)

        sub_type = d.pop("subType", UNSET)

        workload_name = d.pop("workloadName", UNSET)

        list_resource_response_item = cls(
            cluster=cluster,
            error_rate=error_rate,
            id=id,
            is_external=is_external,
            name=name,
            namespace=namespace,
            p50=p50,
            p95=p95,
            requests_rate=requests_rate,
            resource_id=resource_id,
            resource_type=resource_type,
            role=role,
            spans=spans,
            sub_type=sub_type,
            workload_name=workload_name,
        )

        list_resource_response_item.additional_properties = d
        return list_resource_response_item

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
