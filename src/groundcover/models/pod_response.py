from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.container_info import ContainerInfo
    from ..models.warning import Warning_


T = TypeVar("T", bound="PodResponse")


@_attrs_define
class PodResponse:
    """
    Attributes:
        cluster (str | Unset):
        containers (list[ContainerInfo] | Unset):
        cpu_limit (float | Unset):
        cpu_usage (float | Unset):
        creation_time (datetime.datetime | Unset):
        deletion_timestamp (datetime.datetime | Unset):
        env (str | Unset):
        init_containers (list[ContainerInfo] | Unset):
        is_deleted (bool | Unset):
        memory_limit (float | Unset):
        memory_usage (float | Unset):
        name (str | Unset):
        namespace (str | Unset):
        node (str | Unset):
        owner (str | Unset):
        resource_version (str | Unset):
        restarts (int | Unset):
        status (str | Unset):
        uid (str | Unset):
        warnings (list[Warning_] | Unset):
        workload (str | Unset):
    """

    cluster: str | Unset = UNSET
    containers: list[ContainerInfo] | Unset = UNSET
    cpu_limit: float | Unset = UNSET
    cpu_usage: float | Unset = UNSET
    creation_time: datetime.datetime | Unset = UNSET
    deletion_timestamp: datetime.datetime | Unset = UNSET
    env: str | Unset = UNSET
    init_containers: list[ContainerInfo] | Unset = UNSET
    is_deleted: bool | Unset = UNSET
    memory_limit: float | Unset = UNSET
    memory_usage: float | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    node: str | Unset = UNSET
    owner: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    restarts: int | Unset = UNSET
    status: str | Unset = UNSET
    uid: str | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    workload: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        containers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.containers, Unset):
            containers = []
            for containers_item_data in self.containers:
                containers_item = containers_item_data.to_dict()
                containers.append(containers_item)

        cpu_limit = self.cpu_limit

        cpu_usage = self.cpu_usage

        creation_time: str | Unset = UNSET
        if not isinstance(self.creation_time, Unset):
            creation_time = self.creation_time.isoformat()

        deletion_timestamp: str | Unset = UNSET
        if not isinstance(self.deletion_timestamp, Unset):
            deletion_timestamp = self.deletion_timestamp.isoformat()

        env = self.env

        init_containers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.init_containers, Unset):
            init_containers = []
            for init_containers_item_data in self.init_containers:
                init_containers_item = init_containers_item_data.to_dict()
                init_containers.append(init_containers_item)

        is_deleted = self.is_deleted

        memory_limit = self.memory_limit

        memory_usage = self.memory_usage

        name = self.name

        namespace = self.namespace

        node = self.node

        owner = self.owner

        resource_version = self.resource_version

        restarts = self.restarts

        status = self.status

        uid = self.uid

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if containers is not UNSET:
            field_dict["containers"] = containers
        if cpu_limit is not UNSET:
            field_dict["cpuLimit"] = cpu_limit
        if cpu_usage is not UNSET:
            field_dict["cpuUsage"] = cpu_usage
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if deletion_timestamp is not UNSET:
            field_dict["deletionTimestamp"] = deletion_timestamp
        if env is not UNSET:
            field_dict["env"] = env
        if init_containers is not UNSET:
            field_dict["initContainers"] = init_containers
        if is_deleted is not UNSET:
            field_dict["isDeleted"] = is_deleted
        if memory_limit is not UNSET:
            field_dict["memoryLimit"] = memory_limit
        if memory_usage is not UNSET:
            field_dict["memoryUsage"] = memory_usage
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if node is not UNSET:
            field_dict["node"] = node
        if owner is not UNSET:
            field_dict["owner"] = owner
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if restarts is not UNSET:
            field_dict["restarts"] = restarts
        if status is not UNSET:
            field_dict["status"] = status
        if uid is not UNSET:
            field_dict["uid"] = uid
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if workload is not UNSET:
            field_dict["workload"] = workload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.container_info import ContainerInfo
        from ..models.warning import Warning_

        d = dict(src_dict)
        cluster = d.pop("cluster", UNSET)

        _containers = d.pop("containers", UNSET)
        containers: list[ContainerInfo] | Unset = UNSET
        if _containers is not UNSET:
            containers = []
            for containers_item_data in _containers:
                containers_item = ContainerInfo.from_dict(containers_item_data)

                containers.append(containers_item)

        cpu_limit = d.pop("cpuLimit", UNSET)

        cpu_usage = d.pop("cpuUsage", UNSET)

        _creation_time = d.pop("creationTime", UNSET)
        creation_time: datetime.datetime | Unset
        if isinstance(_creation_time, Unset) or _creation_time is None:
            creation_time = UNSET
        else:
            creation_time = parse_datetime(_creation_time)

        _deletion_timestamp = d.pop("deletionTimestamp", UNSET)
        deletion_timestamp: datetime.datetime | Unset
        if isinstance(_deletion_timestamp, Unset) or _deletion_timestamp is None:
            deletion_timestamp = UNSET
        else:
            deletion_timestamp = parse_datetime(_deletion_timestamp)

        env = d.pop("env", UNSET)

        _init_containers = d.pop("initContainers", UNSET)
        init_containers: list[ContainerInfo] | Unset = UNSET
        if _init_containers is not UNSET:
            init_containers = []
            for init_containers_item_data in _init_containers:
                init_containers_item = ContainerInfo.from_dict(init_containers_item_data)

                init_containers.append(init_containers_item)

        is_deleted = d.pop("isDeleted", UNSET)

        memory_limit = d.pop("memoryLimit", UNSET)

        memory_usage = d.pop("memoryUsage", UNSET)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        node = d.pop("node", UNSET)

        owner = d.pop("owner", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        restarts = d.pop("restarts", UNSET)

        status = d.pop("status", UNSET)

        uid = d.pop("uid", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        workload = d.pop("workload", UNSET)

        pod_response = cls(
            cluster=cluster,
            containers=containers,
            cpu_limit=cpu_limit,
            cpu_usage=cpu_usage,
            creation_time=creation_time,
            deletion_timestamp=deletion_timestamp,
            env=env,
            init_containers=init_containers,
            is_deleted=is_deleted,
            memory_limit=memory_limit,
            memory_usage=memory_usage,
            name=name,
            namespace=namespace,
            node=node,
            owner=owner,
            resource_version=resource_version,
            restarts=restarts,
            status=status,
            uid=uid,
            warnings=warnings,
            workload=workload,
        )

        pod_response.additional_properties = d
        return pod_response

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
