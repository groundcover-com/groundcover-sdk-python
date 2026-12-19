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


T = TypeVar("T", bound="JobItem")


@_attrs_define
class JobItem:
    """
    Attributes:
        cluster (str | Unset):
        completed_at (datetime.datetime | Unset):
        completions (int | Unset):
        conditions (list[K8SNodeCondition] | Unset):
        creation_timestamp (datetime.datetime | Unset):
        desired_completions (int | Unset):
        duration (int | Unset):
        env (str | Unset):
        id (str | Unset):
        name (str | Unset):
        namespace (str | Unset):
        resource_version (str | Unset):
        started_at (datetime.datetime | Unset):
        status (str | Unset):
        warnings (list[Warning_] | Unset):
        workload_name (str | Unset):
    """

    cluster: str | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    completions: int | Unset = UNSET
    conditions: list[K8SNodeCondition] | Unset = UNSET
    creation_timestamp: datetime.datetime | Unset = UNSET
    desired_completions: int | Unset = UNSET
    duration: int | Unset = UNSET
    env: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    workload_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        completions = self.completions

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        creation_timestamp: str | Unset = UNSET
        if not isinstance(self.creation_timestamp, Unset):
            creation_timestamp = self.creation_timestamp.isoformat()

        desired_completions = self.desired_completions

        duration = self.duration

        env = self.env

        id = self.id

        name = self.name

        namespace = self.namespace

        resource_version = self.resource_version

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        status = self.status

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
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if completions is not UNSET:
            field_dict["completions"] = completions
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if creation_timestamp is not UNSET:
            field_dict["creationTimestamp"] = creation_timestamp
        if desired_completions is not UNSET:
            field_dict["desiredCompletions"] = desired_completions
        if duration is not UNSET:
            field_dict["duration"] = duration
        if env is not UNSET:
            field_dict["env"] = env
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if status is not UNSET:
            field_dict["status"] = status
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
        cluster = d.pop("cluster", UNSET)

        _completed_at = d.pop("completedAt", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset) or _completed_at is None:
            completed_at = UNSET
        else:
            completed_at = parse_datetime(_completed_at)

        completions = d.pop("completions", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[K8SNodeCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = K8SNodeCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        _creation_timestamp = d.pop("creationTimestamp", UNSET)
        creation_timestamp: datetime.datetime | Unset
        if isinstance(_creation_timestamp, Unset) or _creation_timestamp is None:
            creation_timestamp = UNSET
        else:
            creation_timestamp = parse_datetime(_creation_timestamp)

        desired_completions = d.pop("desiredCompletions", UNSET)

        duration = d.pop("duration", UNSET)

        env = d.pop("env", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset) or _started_at is None:
            started_at = UNSET
        else:
            started_at = parse_datetime(_started_at)

        status = d.pop("status", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        workload_name = d.pop("workloadName", UNSET)

        job_item = cls(
            cluster=cluster,
            completed_at=completed_at,
            completions=completions,
            conditions=conditions,
            creation_timestamp=creation_timestamp,
            desired_completions=desired_completions,
            duration=duration,
            env=env,
            id=id,
            name=name,
            namespace=namespace,
            resource_version=resource_version,
            started_at=started_at,
            status=status,
            warnings=warnings,
            workload_name=workload_name,
        )

        job_item.additional_properties = d
        return job_item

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
