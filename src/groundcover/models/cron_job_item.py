from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.warning import Warning_


T = TypeVar("T", bound="CronJobItem")


@_attrs_define
class CronJobItem:
    """
    Attributes:
        cluster (str | Unset):
        creation_timestamp (datetime.datetime | Unset):
        env (str | Unset):
        id (str | Unset):
        last_schedule_time (datetime.datetime | Unset):
        name (str | Unset):
        namespace (str | Unset):
        resource_version (str | Unset):
        schedule (str | Unset):
        suspend (str | Unset):
        warnings (list[Warning_] | Unset):
        workload_name (str | Unset):
    """

    cluster: str | Unset = UNSET
    creation_timestamp: datetime.datetime | Unset = UNSET
    env: str | Unset = UNSET
    id: str | Unset = UNSET
    last_schedule_time: datetime.datetime | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    schedule: str | Unset = UNSET
    suspend: str | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    workload_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        creation_timestamp: str | Unset = UNSET
        if not isinstance(self.creation_timestamp, Unset):
            creation_timestamp = self.creation_timestamp.isoformat()

        env = self.env

        id = self.id

        last_schedule_time: str | Unset = UNSET
        if not isinstance(self.last_schedule_time, Unset):
            last_schedule_time = self.last_schedule_time.isoformat()

        name = self.name

        namespace = self.namespace

        resource_version = self.resource_version

        schedule = self.schedule

        suspend = self.suspend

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
        if creation_timestamp is not UNSET:
            field_dict["creationTimestamp"] = creation_timestamp
        if env is not UNSET:
            field_dict["env"] = env
        if id is not UNSET:
            field_dict["id"] = id
        if last_schedule_time is not UNSET:
            field_dict["lastScheduleTime"] = last_schedule_time
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if suspend is not UNSET:
            field_dict["suspend"] = suspend
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if workload_name is not UNSET:
            field_dict["workloadName"] = workload_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.warning import Warning_

        d = dict(src_dict)
        cluster = d.pop("cluster", UNSET)

        _creation_timestamp = d.pop("creationTimestamp", UNSET)
        creation_timestamp: datetime.datetime | Unset
        if isinstance(_creation_timestamp, Unset) or _creation_timestamp is None:
            creation_timestamp = UNSET
        else:
            creation_timestamp = parse_datetime(_creation_timestamp)

        env = d.pop("env", UNSET)

        id = d.pop("id", UNSET)

        _last_schedule_time = d.pop("lastScheduleTime", UNSET)
        last_schedule_time: datetime.datetime | Unset
        if isinstance(_last_schedule_time, Unset) or _last_schedule_time is None:
            last_schedule_time = UNSET
        else:
            last_schedule_time = parse_datetime(_last_schedule_time)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        schedule = d.pop("schedule", UNSET)

        suspend = d.pop("suspend", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        workload_name = d.pop("workloadName", UNSET)

        cron_job_item = cls(
            cluster=cluster,
            creation_timestamp=creation_timestamp,
            env=env,
            id=id,
            last_schedule_time=last_schedule_time,
            name=name,
            namespace=namespace,
            resource_version=resource_version,
            schedule=schedule,
            suspend=suspend,
            warnings=warnings,
            workload_name=workload_name,
        )

        cron_job_item.additional_properties = d
        return cron_job_item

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
