from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.log_quota_group_by_item import LogQuotaGroupByItem
from ..models.log_quota_signal import LogQuotaSignal
from ..models.log_quota_unit import LogQuotaUnit

if TYPE_CHECKING:
    from ..models.the_delivery_fields_are_left_out_of_a_quota_that_has_no_monitor import (
        TheDeliveryFieldsAreLeftOutOfAQuotaThatHasNoMonitor,
    )


T = TypeVar("T", bound="LogQuota")


@_attrs_define
class LogQuota:
    """
    Attributes:
        created_at (datetime.datetime):
        created_by (str):
        description (str):
        enabled (bool):
        group_by (list[LogQuotaGroupByItem]): Fields whose every combination of values gets its own limit.
        id (str):
        limit (int): Per interval, in the unit.
        name (str):
        notifications (TheDeliveryFieldsAreLeftOutOfAQuotaThatHasNoMonitor):
        query (str): The gcQL filters a log matches to count.
        signal (LogQuotaSignal):
        unit (LogQuotaUnit):
        updated_at (datetime.datetime):
        updated_by (str):
    """

    created_at: datetime.datetime
    created_by: str
    description: str
    enabled: bool
    group_by: list[LogQuotaGroupByItem]
    id: str
    limit: int
    name: str
    notifications: TheDeliveryFieldsAreLeftOutOfAQuotaThatHasNoMonitor
    query: str
    signal: LogQuotaSignal
    unit: LogQuotaUnit
    updated_at: datetime.datetime
    updated_by: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        created_by = self.created_by

        description = self.description

        enabled = self.enabled

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = group_by_item_data.value
            group_by.append(group_by_item)

        id = self.id

        limit = self.limit

        name = self.name

        notifications = self.notifications.to_dict()

        query = self.query

        signal = self.signal.value

        unit = self.unit.value

        updated_at = self.updated_at.isoformat()

        updated_by = self.updated_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "createdAt": created_at,
                "createdBy": created_by,
                "description": description,
                "enabled": enabled,
                "groupBy": group_by,
                "id": id,
                "limit": limit,
                "name": name,
                "notifications": notifications,
                "query": query,
                "signal": signal,
                "unit": unit,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.the_delivery_fields_are_left_out_of_a_quota_that_has_no_monitor import (
            TheDeliveryFieldsAreLeftOutOfAQuotaThatHasNoMonitor,
        )

        d = dict(src_dict)
        created_at = parse_datetime(d.pop("createdAt"))

        created_by = d.pop("createdBy")

        description = d.pop("description")

        enabled = d.pop("enabled")

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = LogQuotaGroupByItem(group_by_item_data)

            group_by.append(group_by_item)

        id = d.pop("id")

        limit = d.pop("limit")

        name = d.pop("name")

        notifications = TheDeliveryFieldsAreLeftOutOfAQuotaThatHasNoMonitor.from_dict(d.pop("notifications"))

        query = d.pop("query")

        signal = LogQuotaSignal(d.pop("signal"))

        unit = LogQuotaUnit(d.pop("unit"))

        updated_at = parse_datetime(d.pop("updatedAt"))

        updated_by = d.pop("updatedBy")

        log_quota = cls(
            created_at=created_at,
            created_by=created_by,
            description=description,
            enabled=enabled,
            group_by=group_by,
            id=id,
            limit=limit,
            name=name,
            notifications=notifications,
            query=query,
            signal=signal,
            unit=unit,
            updated_at=updated_at,
            updated_by=updated_by,
        )

        log_quota.additional_properties = d
        return log_quota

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
