from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.log_quota_settings_interval import LogQuotaSettingsInterval
from ..models.log_quota_settings_signal import LogQuotaSettingsSignal
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="LogQuotaSettings")


@_attrs_define
class LogQuotaSettings:
    """
    Attributes:
        interval (LogQuotaSettingsInterval): What every limit is per: the UTC hour or the UTC day.
        signal (LogQuotaSettingsSignal):
        updated_at (datetime.datetime):
        updated_by (str):
        warning (str | Unset): What a change of interval did to the counts.
    """

    interval: LogQuotaSettingsInterval
    signal: LogQuotaSettingsSignal
    updated_at: datetime.datetime
    updated_by: str
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interval = self.interval.value

        signal = self.signal.value

        updated_at = self.updated_at.isoformat()

        updated_by = self.updated_by

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "interval": interval,
                "signal": signal,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
            }
        )
        if warning is not UNSET:
            field_dict["warning"] = warning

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
        interval = LogQuotaSettingsInterval(d.pop("interval"))

        signal = LogQuotaSettingsSignal(d.pop("signal"))

        updated_at = parse_datetime(d.pop("updatedAt"))

        updated_by = d.pop("updatedBy")

        warning = d.pop("warning", UNSET)

        log_quota_settings = cls(
            interval=interval,
            signal=signal,
            updated_at=updated_at,
            updated_by=updated_by,
            warning=warning,
        )

        log_quota_settings.additional_properties = d
        return log_quota_settings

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
