from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="K8SObjectCondition")


@_attrs_define
class K8SObjectCondition:
    """
    Attributes:
        last_transition_time (datetime.datetime | Unset):
        last_update_time (datetime.datetime | Unset):
        message (str | Unset):
        reason (str | Unset):
        status (str | Unset):
        type_ (str | Unset):
    """

    last_transition_time: datetime.datetime | Unset = UNSET
    last_update_time: datetime.datetime | Unset = UNSET
    message: str | Unset = UNSET
    reason: str | Unset = UNSET
    status: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_transition_time: str | Unset = UNSET
        if not isinstance(self.last_transition_time, Unset):
            last_transition_time = self.last_transition_time.isoformat()

        last_update_time: str | Unset = UNSET
        if not isinstance(self.last_update_time, Unset):
            last_update_time = self.last_update_time.isoformat()

        message = self.message

        reason = self.reason

        status = self.status

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_transition_time is not UNSET:
            field_dict["lastTransitionTime"] = last_transition_time
        if last_update_time is not UNSET:
            field_dict["lastUpdateTime"] = last_update_time
        if message is not UNSET:
            field_dict["message"] = message
        if reason is not UNSET:
            field_dict["reason"] = reason
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_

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
        _last_transition_time = d.pop("lastTransitionTime", UNSET)
        last_transition_time: datetime.datetime | Unset
        if isinstance(_last_transition_time, Unset) or _last_transition_time is None:
            last_transition_time = UNSET
        else:
            last_transition_time = parse_datetime(_last_transition_time)

        _last_update_time = d.pop("lastUpdateTime", UNSET)
        last_update_time: datetime.datetime | Unset
        if isinstance(_last_update_time, Unset) or _last_update_time is None:
            last_update_time = UNSET
        else:
            last_update_time = parse_datetime(_last_update_time)

        message = d.pop("message", UNSET)

        reason = d.pop("reason", UNSET)

        status = d.pop("status", UNSET)

        type_ = d.pop("type", UNSET)

        k8s_object_condition = cls(
            last_transition_time=last_transition_time,
            last_update_time=last_update_time,
            message=message,
            reason=reason,
            status=status,
            type_=type_,
        )

        k8s_object_condition.additional_properties = d
        return k8s_object_condition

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
