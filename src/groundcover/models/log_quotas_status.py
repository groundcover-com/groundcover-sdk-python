from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.log_quota_status import LogQuotaStatus


T = TypeVar("T", bound="LogQuotasStatus")


@_attrs_define
class LogQuotasStatus:
    """
    Attributes:
        checked_at (datetime.datetime):
        quotas (list[LogQuotaStatus]):
    """

    checked_at: datetime.datetime
    quotas: list[LogQuotaStatus]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checked_at = self.checked_at.isoformat()

        quotas = []
        for quotas_item_data in self.quotas:
            quotas_item = quotas_item_data.to_dict()
            quotas.append(quotas_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checkedAt": checked_at,
                "quotas": quotas,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.log_quota_status import LogQuotaStatus

        d = dict(src_dict)
        checked_at = parse_datetime(d.pop("checkedAt"))

        quotas = []
        _quotas = d.pop("quotas")
        for quotas_item_data in _quotas:
            quotas_item = LogQuotaStatus.from_dict(quotas_item_data)

            quotas.append(quotas_item)

        log_quotas_status = cls(
            checked_at=checked_at,
            quotas=quotas,
        )

        log_quotas_status.additional_properties = d
        return log_quotas_status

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
