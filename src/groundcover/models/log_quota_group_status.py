from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.log_quota_group_status_stage import LogQuotaGroupStatusStage

if TYPE_CHECKING:
    from ..models.log_quota_group_status_group import LogQuotaGroupStatusGroup


T = TypeVar("T", bound="LogQuotaGroupStatus")


@_attrs_define
class LogQuotaGroupStatus:
    """
    Attributes:
        group (LogQuotaGroupStatusGroup): The value of each field the quota groups by.
        limit (int):
        resets_at (datetime.datetime):
        stage (LogQuotaGroupStatusStage):
        used (int):
    """

    group: LogQuotaGroupStatusGroup
    limit: int
    resets_at: datetime.datetime
    stage: LogQuotaGroupStatusStage
    used: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group = self.group.to_dict()

        limit = self.limit

        resets_at = self.resets_at.isoformat()

        stage = self.stage.value

        used = self.used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "group": group,
                "limit": limit,
                "resetsAt": resets_at,
                "stage": stage,
                "used": used,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.log_quota_group_status_group import LogQuotaGroupStatusGroup

        d = dict(src_dict)
        group = LogQuotaGroupStatusGroup.from_dict(d.pop("group"))

        limit = d.pop("limit")

        resets_at = parse_datetime(d.pop("resetsAt"))

        stage = LogQuotaGroupStatusStage(d.pop("stage"))

        used = d.pop("used")

        log_quota_group_status = cls(
            group=group,
            limit=limit,
            resets_at=resets_at,
            stage=stage,
            used=used,
        )

        log_quota_group_status.additional_properties = d
        return log_quota_group_status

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
