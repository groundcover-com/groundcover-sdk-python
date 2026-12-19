from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="EventResponse")


@_attrs_define
class EventResponse:
    """
    Attributes:
        count (int | Unset):
        first_seen (datetime.datetime | Unset):
        instance (str | Unset):
        involved_object_uid (str | Unset):
        last_seen (datetime.datetime | Unset):
        message (str | Unset):
        namespace (str | Unset):
        object_kind (str | Unset):
        reason (str | Unset):
        timestamp (datetime.datetime | Unset):
        type_ (str | Unset):
        uid (str | Unset):
        workload (str | Unset):
    """

    count: int | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    instance: str | Unset = UNSET
    involved_object_uid: str | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    message: str | Unset = UNSET
    namespace: str | Unset = UNSET
    object_kind: str | Unset = UNSET
    reason: str | Unset = UNSET
    timestamp: datetime.datetime | Unset = UNSET
    type_: str | Unset = UNSET
    uid: str | Unset = UNSET
    workload: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        instance = self.instance

        involved_object_uid = self.involved_object_uid

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        message = self.message

        namespace = self.namespace

        object_kind = self.object_kind

        reason = self.reason

        timestamp: str | Unset = UNSET
        if not isinstance(self.timestamp, Unset):
            timestamp = self.timestamp.isoformat()

        type_ = self.type_

        uid = self.uid

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if instance is not UNSET:
            field_dict["instance"] = instance
        if involved_object_uid is not UNSET:
            field_dict["involvedObjectUid"] = involved_object_uid
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if message is not UNSET:
            field_dict["message"] = message
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if object_kind is not UNSET:
            field_dict["object_kind"] = object_kind
        if reason is not UNSET:
            field_dict["reason"] = reason
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if type_ is not UNSET:
            field_dict["type"] = type_
        if uid is not UNSET:
            field_dict["uid"] = uid
        if workload is not UNSET:
            field_dict["workload"] = workload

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
        count = d.pop("count", UNSET)

        _first_seen = d.pop("firstSeen", UNSET)
        first_seen: datetime.datetime | Unset
        if isinstance(_first_seen, Unset) or _first_seen is None:
            first_seen = UNSET
        else:
            first_seen = parse_datetime(_first_seen)

        instance = d.pop("instance", UNSET)

        involved_object_uid = d.pop("involvedObjectUid", UNSET)

        _last_seen = d.pop("lastSeen", UNSET)
        last_seen: datetime.datetime | Unset
        if isinstance(_last_seen, Unset) or _last_seen is None:
            last_seen = UNSET
        else:
            last_seen = parse_datetime(_last_seen)

        message = d.pop("message", UNSET)

        namespace = d.pop("namespace", UNSET)

        object_kind = d.pop("object_kind", UNSET)

        reason = d.pop("reason", UNSET)

        _timestamp = d.pop("timestamp", UNSET)
        timestamp: datetime.datetime | Unset
        if isinstance(_timestamp, Unset) or _timestamp is None:
            timestamp = UNSET
        else:
            timestamp = parse_datetime(_timestamp)

        type_ = d.pop("type", UNSET)

        uid = d.pop("uid", UNSET)

        workload = d.pop("workload", UNSET)

        event_response = cls(
            count=count,
            first_seen=first_seen,
            instance=instance,
            involved_object_uid=involved_object_uid,
            last_seen=last_seen,
            message=message,
            namespace=namespace,
            object_kind=object_kind,
            reason=reason,
            timestamp=timestamp,
            type_=type_,
            uid=uid,
            workload=workload,
        )

        event_response.additional_properties = d
        return event_response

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
