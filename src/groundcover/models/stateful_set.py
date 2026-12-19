from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.k8s_node_condition import K8SNodeCondition
    from ..models.warning import Warning_


T = TypeVar("T", bound="StatefulSet")


@_attrs_define
class StatefulSet:
    """
    Attributes:
        available (int | Unset):
        cluster (str | Unset):
        conditions (list[K8SNodeCondition] | Unset):
        creation_time (datetime.datetime | Unset):
        desired (int | Unset):
        env (str | Unset):
        id (str | Unset):
        name (str | Unset):
        namespace (str | Unset):
        ready (int | Unset):
        resource_version (str | Unset):
        warnings (list[Warning_] | Unset):
        workload_name (str | Unset):
    """

    available: int | Unset = UNSET
    cluster: str | Unset = UNSET
    conditions: list[K8SNodeCondition] | Unset = UNSET
    creation_time: datetime.datetime | Unset = UNSET
    desired: int | Unset = UNSET
    env: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    ready: int | Unset = UNSET
    resource_version: str | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    workload_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        cluster = self.cluster

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        creation_time: str | Unset = UNSET
        if not isinstance(self.creation_time, Unset):
            creation_time = self.creation_time.isoformat()

        desired = self.desired

        env = self.env

        id = self.id

        name = self.name

        namespace = self.namespace

        ready = self.ready

        resource_version = self.resource_version

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        workload_name = self.workload_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available is not UNSET:
            field_dict["available"] = available
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if desired is not UNSET:
            field_dict["desired"] = desired
        if env is not UNSET:
            field_dict["env"] = env
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if ready is not UNSET:
            field_dict["ready"] = ready
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if workload_name is not UNSET:
            field_dict["workloadName"] = workload_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.k8s_node_condition import K8SNodeCondition
        from ..models.warning import Warning_

        d = dict(src_dict)
        available = d.pop("available", UNSET)

        cluster = d.pop("cluster", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[K8SNodeCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = K8SNodeCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        _creation_time = d.pop("creationTime", UNSET)
        creation_time: datetime.datetime | Unset
        if isinstance(_creation_time, Unset) or _creation_time is None:
            creation_time = UNSET
        else:
            creation_time = parse_datetime(_creation_time)

        desired = d.pop("desired", UNSET)

        env = d.pop("env", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        ready = d.pop("ready", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        workload_name = d.pop("workloadName", UNSET)

        stateful_set = cls(
            available=available,
            cluster=cluster,
            conditions=conditions,
            creation_time=creation_time,
            desired=desired,
            env=env,
            id=id,
            name=name,
            namespace=namespace,
            ready=ready,
            resource_version=resource_version,
            warnings=warnings,
            workload_name=workload_name,
        )

        stateful_set.additional_properties = d
        return stateful_set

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
