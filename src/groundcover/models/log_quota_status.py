from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.log_quota_group_status import LogQuotaGroupStatus


T = TypeVar("T", bound="LogQuotaStatus")


@_attrs_define
class LogQuotaStatus:
    """
    Attributes:
        groups (list[LogQuotaGroupStatus]): The groups at their warning or limit, highest first.
        id (str):
        stale (bool): The last check couldn't count the quota, so its groups are from an earlier one.
        truncated (bool): More groups than the response lists are at their warning or limit.
        updated_at (datetime.datetime): The updatedAt of the quota that was counted.
    """

    groups: list[LogQuotaGroupStatus]
    id: str
    stale: bool
    truncated: bool
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        id = self.id

        stale = self.stale

        truncated = self.truncated

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groups": groups,
                "id": id,
                "stale": stale,
                "truncated": truncated,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.log_quota_group_status import LogQuotaGroupStatus

        d = dict(src_dict)
        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = LogQuotaGroupStatus.from_dict(groups_item_data)

            groups.append(groups_item)

        id = d.pop("id")

        stale = d.pop("stale")

        truncated = d.pop("truncated")

        updated_at = parse_datetime(d.pop("updatedAt"))

        log_quota_status = cls(
            groups=groups,
            id=id,
            stale=stale,
            truncated=truncated,
            updated_at=updated_at,
        )

        log_quota_status.additional_properties = d
        return log_quota_status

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
