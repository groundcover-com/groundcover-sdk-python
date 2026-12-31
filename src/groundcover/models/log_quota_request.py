from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.log_quota_request_group_by_item import LogQuotaRequestGroupByItem
from ..models.log_quota_request_unit import LogQuotaRequestUnit
from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.a_field_left_out_takes_its_default import AFieldLeftOutTakesItsDefault


T = TypeVar("T", bound="LogQuotaRequest")


@_attrs_define
class LogQuotaRequest:
    """
    Attributes:
        limit (int):
        name (str):
        query (str):
        unit (LogQuotaRequestUnit):
        description (str | Unset):
        enabled (bool | Unset): Left out, a new quota is on and an existing one stays as it is.
        group_by (list[LogQuotaRequestGroupByItem] | Unset):
        notifications (AFieldLeftOutTakesItsDefault | Unset):
    """

    limit: int
    name: str
    query: str
    unit: LogQuotaRequestUnit
    description: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    group_by: list[LogQuotaRequestGroupByItem] | Unset = UNSET
    notifications: AFieldLeftOutTakesItsDefault | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        name = self.name

        query = self.query

        unit = self.unit.value

        description = self.description

        enabled = self.enabled

        group_by: list[str] | Unset = UNSET
        if not isinstance(self.group_by, Unset):
            group_by = []
            for group_by_item_data in self.group_by:
                group_by_item = group_by_item_data.value
                group_by.append(group_by_item)

        notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = self.notifications.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limit": limit,
                "name": name,
                "query": query,
                "unit": unit,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if notifications is not UNSET:
            field_dict["notifications"] = notifications

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.a_field_left_out_takes_its_default import AFieldLeftOutTakesItsDefault

        d = dict(src_dict)
        limit = d.pop("limit")

        name = d.pop("name")

        query = d.pop("query")

        unit = LogQuotaRequestUnit(d.pop("unit"))

        description = d.pop("description", UNSET)

        enabled = d.pop("enabled", UNSET)

        _group_by = d.pop("groupBy", UNSET)
        group_by: list[LogQuotaRequestGroupByItem] | Unset = UNSET
        if _group_by is not UNSET:
            group_by = []
            for group_by_item_data in _group_by:
                group_by_item = LogQuotaRequestGroupByItem(group_by_item_data)

                group_by.append(group_by_item)

        _notifications = d.pop("notifications", UNSET)
        notifications: AFieldLeftOutTakesItsDefault | Unset
        if isinstance(_notifications, Unset) or _notifications is None:
            notifications = UNSET
        else:
            notifications = AFieldLeftOutTakesItsDefault.from_dict(_notifications)

        log_quota_request = cls(
            limit=limit,
            name=name,
            query=query,
            unit=unit,
            description=description,
            enabled=enabled,
            group_by=group_by,
            notifications=notifications,
        )

        log_quota_request.additional_properties = d
        return log_quota_request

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
