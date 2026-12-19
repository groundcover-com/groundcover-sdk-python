from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="BatchUpdatePauseStateMonitorsError")


@_attrs_define
class BatchUpdatePauseStateMonitorsError:
    """
    Attributes:
        code (str | Unset): Code and Details mirror the single-save error contract
            (respondMonitorError) so the UI can render the same formatted, per-field
            toast for a failed pause/resume. Both are optional for backward
            compatibility: older clients keep reading Message.
        details (Any | Unset):
        message (str | Unset):
        title (str | Unset):
    """

    code: str | Unset = UNSET
    details: Any | Unset = UNSET
    message: str | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        details = self.details

        message = self.message

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["Code"] = code
        if details is not UNSET:
            field_dict["Details"] = details
        if message is not UNSET:
            field_dict["Message"] = message
        if title is not UNSET:
            field_dict["Title"] = title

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
        code = d.pop("Code", UNSET)

        details = d.pop("Details", UNSET)

        message = d.pop("Message", UNSET)

        title = d.pop("Title", UNSET)

        batch_update_pause_state_monitors_error = cls(
            code=code,
            details=details,
            message=message,
            title=title,
        )

        batch_update_pause_state_monitors_error.additional_properties = d
        return batch_update_pause_state_monitors_error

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
