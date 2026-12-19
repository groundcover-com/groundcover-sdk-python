from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="GroupedRowChecksSettings")


@_attrs_define
class GroupedRowChecksSettings:
    """GroupedRowChecksSettings moves the exact comparisons of filters that carry a text-index
    prefilter into one identity() per AND. ClickHouse then counts them as one condition
    toward the 32-element limit (26.8 and earlier) for combining skip indexes across OR, so
    the prefilters keep pruning. Results don't change.

        Attributes:
            logs (bool | Unset):
            traces (bool | Unset):
    """

    logs: bool | Unset = UNSET
    traces: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        logs = self.logs

        traces = self.traces

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if logs is not UNSET:
            field_dict["logs"] = logs
        if traces is not UNSET:
            field_dict["traces"] = traces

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
        logs = d.pop("logs", UNSET)

        traces = d.pop("traces", UNSET)

        grouped_row_checks_settings = cls(
            logs=logs,
            traces=traces,
        )

        grouped_row_checks_settings.additional_properties = d
        return grouped_row_checks_settings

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
