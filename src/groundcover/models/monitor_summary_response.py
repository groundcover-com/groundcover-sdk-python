from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.monitor_summary_item import MonitorSummaryItem


T = TypeVar("T", bound="MonitorSummaryResponse")


@_attrs_define
class MonitorSummaryResponse:
    """
    Attributes:
        has_monitors (bool | Unset):
        results (list[MonitorSummaryItem] | Unset):
    """

    has_monitors: bool | Unset = UNSET
    results: list[MonitorSummaryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        has_monitors = self.has_monitors

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if has_monitors is not UNSET:
            field_dict["hasMonitors"] = has_monitors
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.monitor_summary_item import MonitorSummaryItem

        d = dict(src_dict)
        has_monitors = d.pop("hasMonitors", UNSET)

        _results = d.pop("results", UNSET)
        results: list[MonitorSummaryItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = MonitorSummaryItem.from_dict(results_item_data)

                results.append(results_item)

        monitor_summary_response = cls(
            has_monitors=has_monitors,
            results=results,
        )

        monitor_summary_response.additional_properties = d
        return monitor_summary_response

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
