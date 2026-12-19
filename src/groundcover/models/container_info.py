from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ContainerInfo")


@_attrs_define
class ContainerInfo:
    """
    Attributes:
        container_id (str | Unset):
        exit_code (int | Unset):
        finished_at (datetime.datetime | Unset):
        message (str | Unset):
        name (str | Unset):
        reason (str | Unset):
        started_at (datetime.datetime | Unset):
        status (str | Unset):
    """

    container_id: str | Unset = UNSET
    exit_code: int | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    message: str | Unset = UNSET
    name: str | Unset = UNSET
    reason: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        container_id = self.container_id

        exit_code = self.exit_code

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        message = self.message

        name = self.name

        reason = self.reason

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if container_id is not UNSET:
            field_dict["containerId"] = container_id
        if exit_code is not UNSET:
            field_dict["exitCode"] = exit_code
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if message is not UNSET:
            field_dict["message"] = message
        if name is not UNSET:
            field_dict["name"] = name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if status is not UNSET:
            field_dict["status"] = status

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
        container_id = d.pop("containerId", UNSET)

        exit_code = d.pop("exitCode", UNSET)

        _finished_at = d.pop("finishedAt", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset) or _finished_at is None:
            finished_at = UNSET
        else:
            finished_at = parse_datetime(_finished_at)

        message = d.pop("message", UNSET)

        name = d.pop("name", UNSET)

        reason = d.pop("reason", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset) or _started_at is None:
            started_at = UNSET
        else:
            started_at = parse_datetime(_started_at)

        status = d.pop("status", UNSET)

        container_info = cls(
            container_id=container_id,
            exit_code=exit_code,
            finished_at=finished_at,
            message=message,
            name=name,
            reason=reason,
            started_at=started_at,
            status=status,
        )

        container_info.additional_properties = d
        return container_info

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
