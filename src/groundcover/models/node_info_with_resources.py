from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_info_with_resources_pods import NodeInfoWithResourcesPods
    from ..models.taint import Taint
    from ..models.warning import Warning_


T = TypeVar("T", bound="NodeInfoWithResources")


@_attrs_define
class NodeInfoWithResources:
    """
    Attributes:
        cluster (str | Unset):
        cpu_allocatable (float | Unset):
        cpu_usage (float | Unset):
        cpu_usage_percent (float | Unset):
        creation_timestamp (datetime.datetime | Unset):
        deletion_timestamp (datetime.datetime | Unset):
        disk_size (float | Unset):
        disk_usage (float | Unset):
        disk_usage_percent (float | Unset):
        env (str | Unset):
        is_deleted (bool | Unset):
        kubelet_version (str | Unset):
        memory_allocatable (float | Unset):
        memory_used (float | Unset):
        memory_used_percent (float | Unset):
        name (str | Unset):
        node_uid (str | Unset):
        pods (NodeInfoWithResourcesPods | Unset):
        status (str | Unset):
        taints (list[Taint] | Unset):
        warnings (list[Warning_] | Unset):
    """

    cluster: str | Unset = UNSET
    cpu_allocatable: float | Unset = UNSET
    cpu_usage: float | Unset = UNSET
    cpu_usage_percent: float | Unset = UNSET
    creation_timestamp: datetime.datetime | Unset = UNSET
    deletion_timestamp: datetime.datetime | Unset = UNSET
    disk_size: float | Unset = UNSET
    disk_usage: float | Unset = UNSET
    disk_usage_percent: float | Unset = UNSET
    env: str | Unset = UNSET
    is_deleted: bool | Unset = UNSET
    kubelet_version: str | Unset = UNSET
    memory_allocatable: float | Unset = UNSET
    memory_used: float | Unset = UNSET
    memory_used_percent: float | Unset = UNSET
    name: str | Unset = UNSET
    node_uid: str | Unset = UNSET
    pods: NodeInfoWithResourcesPods | Unset = UNSET
    status: str | Unset = UNSET
    taints: list[Taint] | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        cpu_allocatable = self.cpu_allocatable

        cpu_usage = self.cpu_usage

        cpu_usage_percent = self.cpu_usage_percent

        creation_timestamp: str | Unset = UNSET
        if not isinstance(self.creation_timestamp, Unset):
            creation_timestamp = self.creation_timestamp.isoformat()

        deletion_timestamp: str | Unset = UNSET
        if not isinstance(self.deletion_timestamp, Unset):
            deletion_timestamp = self.deletion_timestamp.isoformat()

        disk_size = self.disk_size

        disk_usage = self.disk_usage

        disk_usage_percent = self.disk_usage_percent

        env = self.env

        is_deleted = self.is_deleted

        kubelet_version = self.kubelet_version

        memory_allocatable = self.memory_allocatable

        memory_used = self.memory_used

        memory_used_percent = self.memory_used_percent

        name = self.name

        node_uid = self.node_uid

        pods: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pods, Unset):
            pods = self.pods.to_dict()

        status = self.status

        taints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.taints, Unset):
            taints = []
            for taints_item_data in self.taints:
                taints_item = taints_item_data.to_dict()
                taints.append(taints_item)

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if cpu_allocatable is not UNSET:
            field_dict["cpuAllocatable"] = cpu_allocatable
        if cpu_usage is not UNSET:
            field_dict["cpuUsage"] = cpu_usage
        if cpu_usage_percent is not UNSET:
            field_dict["cpuUsagePercent"] = cpu_usage_percent
        if creation_timestamp is not UNSET:
            field_dict["creationTimestamp"] = creation_timestamp
        if deletion_timestamp is not UNSET:
            field_dict["deletionTimestamp"] = deletion_timestamp
        if disk_size is not UNSET:
            field_dict["diskSize"] = disk_size
        if disk_usage is not UNSET:
            field_dict["diskUsage"] = disk_usage
        if disk_usage_percent is not UNSET:
            field_dict["diskUsagePercent"] = disk_usage_percent
        if env is not UNSET:
            field_dict["env"] = env
        if is_deleted is not UNSET:
            field_dict["isDeleted"] = is_deleted
        if kubelet_version is not UNSET:
            field_dict["kubeletVersion"] = kubelet_version
        if memory_allocatable is not UNSET:
            field_dict["memoryAllocatable"] = memory_allocatable
        if memory_used is not UNSET:
            field_dict["memoryUsed"] = memory_used
        if memory_used_percent is not UNSET:
            field_dict["memoryUsedPercent"] = memory_used_percent
        if name is not UNSET:
            field_dict["name"] = name
        if node_uid is not UNSET:
            field_dict["nodeUID"] = node_uid
        if pods is not UNSET:
            field_dict["pods"] = pods
        if status is not UNSET:
            field_dict["status"] = status
        if taints is not UNSET:
            field_dict["taints"] = taints
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_info_with_resources_pods import NodeInfoWithResourcesPods
        from ..models.taint import Taint
        from ..models.warning import Warning_

        d = dict(src_dict)
        cluster = d.pop("cluster", UNSET)

        cpu_allocatable = d.pop("cpuAllocatable", UNSET)

        cpu_usage = d.pop("cpuUsage", UNSET)

        cpu_usage_percent = d.pop("cpuUsagePercent", UNSET)

        _creation_timestamp = d.pop("creationTimestamp", UNSET)
        creation_timestamp: datetime.datetime | Unset
        if isinstance(_creation_timestamp, Unset) or _creation_timestamp is None:
            creation_timestamp = UNSET
        else:
            creation_timestamp = parse_datetime(_creation_timestamp)

        _deletion_timestamp = d.pop("deletionTimestamp", UNSET)
        deletion_timestamp: datetime.datetime | Unset
        if isinstance(_deletion_timestamp, Unset) or _deletion_timestamp is None:
            deletion_timestamp = UNSET
        else:
            deletion_timestamp = parse_datetime(_deletion_timestamp)

        disk_size = d.pop("diskSize", UNSET)

        disk_usage = d.pop("diskUsage", UNSET)

        disk_usage_percent = d.pop("diskUsagePercent", UNSET)

        env = d.pop("env", UNSET)

        is_deleted = d.pop("isDeleted", UNSET)

        kubelet_version = d.pop("kubeletVersion", UNSET)

        memory_allocatable = d.pop("memoryAllocatable", UNSET)

        memory_used = d.pop("memoryUsed", UNSET)

        memory_used_percent = d.pop("memoryUsedPercent", UNSET)

        name = d.pop("name", UNSET)

        node_uid = d.pop("nodeUID", UNSET)

        _pods = d.pop("pods", UNSET)
        pods: NodeInfoWithResourcesPods | Unset
        if isinstance(_pods, Unset) or _pods is None:
            pods = UNSET
        else:
            pods = NodeInfoWithResourcesPods.from_dict(_pods)

        status = d.pop("status", UNSET)

        _taints = d.pop("taints", UNSET)
        taints: list[Taint] | Unset = UNSET
        if _taints is not UNSET:
            taints = []
            for taints_item_data in _taints:
                taints_item = Taint.from_dict(taints_item_data)

                taints.append(taints_item)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        node_info_with_resources = cls(
            cluster=cluster,
            cpu_allocatable=cpu_allocatable,
            cpu_usage=cpu_usage,
            cpu_usage_percent=cpu_usage_percent,
            creation_timestamp=creation_timestamp,
            deletion_timestamp=deletion_timestamp,
            disk_size=disk_size,
            disk_usage=disk_usage,
            disk_usage_percent=disk_usage_percent,
            env=env,
            is_deleted=is_deleted,
            kubelet_version=kubelet_version,
            memory_allocatable=memory_allocatable,
            memory_used=memory_used,
            memory_used_percent=memory_used_percent,
            name=name,
            node_uid=node_uid,
            pods=pods,
            status=status,
            taints=taints,
            warnings=warnings,
        )

        node_info_with_resources.additional_properties = d
        return node_info_with_resources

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
