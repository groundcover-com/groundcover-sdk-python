from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="HostInfoWithResources")


@_attrs_define
class HostInfoWithResources:
    """
    Attributes:
        cloud_name (str | Unset):
        cloud_provider (str | Unset):
        cluster (str | Unset):
        cpu_capacity (float | Unset):
        cpu_usage (float | Unset):
        cpu_usage_percent (float | Unset):
        disk_size (float | Unset):
        disk_usage (float | Unset):
        disk_usage_percent (float | Unset):
        env (str | Unset):
        host_name (str | Unset):
        instance_id (str | Unset):
        instance_type (str | Unset):
        last_booted (datetime.datetime | Unset):
        memory_capacity (float | Unset):
        memory_used (float | Unset):
        memory_used_percent (float | Unset):
        name (str | Unset):
        region (str | Unset):
        uid (str | Unset):
    """

    cloud_name: str | Unset = UNSET
    cloud_provider: str | Unset = UNSET
    cluster: str | Unset = UNSET
    cpu_capacity: float | Unset = UNSET
    cpu_usage: float | Unset = UNSET
    cpu_usage_percent: float | Unset = UNSET
    disk_size: float | Unset = UNSET
    disk_usage: float | Unset = UNSET
    disk_usage_percent: float | Unset = UNSET
    env: str | Unset = UNSET
    host_name: str | Unset = UNSET
    instance_id: str | Unset = UNSET
    instance_type: str | Unset = UNSET
    last_booted: datetime.datetime | Unset = UNSET
    memory_capacity: float | Unset = UNSET
    memory_used: float | Unset = UNSET
    memory_used_percent: float | Unset = UNSET
    name: str | Unset = UNSET
    region: str | Unset = UNSET
    uid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_name = self.cloud_name

        cloud_provider = self.cloud_provider

        cluster = self.cluster

        cpu_capacity = self.cpu_capacity

        cpu_usage = self.cpu_usage

        cpu_usage_percent = self.cpu_usage_percent

        disk_size = self.disk_size

        disk_usage = self.disk_usage

        disk_usage_percent = self.disk_usage_percent

        env = self.env

        host_name = self.host_name

        instance_id = self.instance_id

        instance_type = self.instance_type

        last_booted: str | Unset = UNSET
        if not isinstance(self.last_booted, Unset):
            last_booted = self.last_booted.isoformat()

        memory_capacity = self.memory_capacity

        memory_used = self.memory_used

        memory_used_percent = self.memory_used_percent

        name = self.name

        region = self.region

        uid = self.uid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cloud_name is not UNSET:
            field_dict["cloudName"] = cloud_name
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if cpu_capacity is not UNSET:
            field_dict["cpuCapacity"] = cpu_capacity
        if cpu_usage is not UNSET:
            field_dict["cpuUsage"] = cpu_usage
        if cpu_usage_percent is not UNSET:
            field_dict["cpuUsagePercent"] = cpu_usage_percent
        if disk_size is not UNSET:
            field_dict["diskSize"] = disk_size
        if disk_usage is not UNSET:
            field_dict["diskUsage"] = disk_usage
        if disk_usage_percent is not UNSET:
            field_dict["diskUsagePercent"] = disk_usage_percent
        if env is not UNSET:
            field_dict["env"] = env
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if instance_id is not UNSET:
            field_dict["instanceId"] = instance_id
        if instance_type is not UNSET:
            field_dict["instanceType"] = instance_type
        if last_booted is not UNSET:
            field_dict["lastBooted"] = last_booted
        if memory_capacity is not UNSET:
            field_dict["memoryCapacity"] = memory_capacity
        if memory_used is not UNSET:
            field_dict["memoryUsed"] = memory_used
        if memory_used_percent is not UNSET:
            field_dict["memoryUsedPercent"] = memory_used_percent
        if name is not UNSET:
            field_dict["name"] = name
        if region is not UNSET:
            field_dict["region"] = region
        if uid is not UNSET:
            field_dict["uid"] = uid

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
        cloud_name = d.pop("cloudName", UNSET)

        cloud_provider = d.pop("cloudProvider", UNSET)

        cluster = d.pop("cluster", UNSET)

        cpu_capacity = d.pop("cpuCapacity", UNSET)

        cpu_usage = d.pop("cpuUsage", UNSET)

        cpu_usage_percent = d.pop("cpuUsagePercent", UNSET)

        disk_size = d.pop("diskSize", UNSET)

        disk_usage = d.pop("diskUsage", UNSET)

        disk_usage_percent = d.pop("diskUsagePercent", UNSET)

        env = d.pop("env", UNSET)

        host_name = d.pop("hostName", UNSET)

        instance_id = d.pop("instanceId", UNSET)

        instance_type = d.pop("instanceType", UNSET)

        _last_booted = d.pop("lastBooted", UNSET)
        last_booted: datetime.datetime | Unset
        if isinstance(_last_booted, Unset) or _last_booted is None:
            last_booted = UNSET
        else:
            last_booted = parse_datetime(_last_booted)

        memory_capacity = d.pop("memoryCapacity", UNSET)

        memory_used = d.pop("memoryUsed", UNSET)

        memory_used_percent = d.pop("memoryUsedPercent", UNSET)

        name = d.pop("name", UNSET)

        region = d.pop("region", UNSET)

        uid = d.pop("uid", UNSET)

        host_info_with_resources = cls(
            cloud_name=cloud_name,
            cloud_provider=cloud_provider,
            cluster=cluster,
            cpu_capacity=cpu_capacity,
            cpu_usage=cpu_usage,
            cpu_usage_percent=cpu_usage_percent,
            disk_size=disk_size,
            disk_usage=disk_usage,
            disk_usage_percent=disk_usage_percent,
            env=env,
            host_name=host_name,
            instance_id=instance_id,
            instance_type=instance_type,
            last_booted=last_booted,
            memory_capacity=memory_capacity,
            memory_used=memory_used,
            memory_used_percent=memory_used_percent,
            name=name,
            region=region,
            uid=uid,
        )

        host_info_with_resources.additional_properties = d
        return host_info_with_resources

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
