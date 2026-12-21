from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="PutWorkloadsConfigByQueryResponseCountsTheWorkloadsTheFilterMatchedByWhatHappenedToEach")


@_attrs_define
class PutWorkloadsConfigByQueryResponseCountsTheWorkloadsTheFilterMatchedByWhatHappenedToEach:
    """
    Attributes:
        changed (int | Unset): Workloads whose setting changed.
        unavailable (int | Unset): Workloads left off when enabling, because their cluster runs no mutator yet.
        unchanged (int | Unset): Workloads that already had the requested setting.
    """

    changed: int | Unset = UNSET
    unavailable: int | Unset = UNSET
    unchanged: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changed = self.changed

        unavailable = self.unavailable

        unchanged = self.unchanged

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changed is not UNSET:
            field_dict["changed"] = changed
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable
        if unchanged is not UNSET:
            field_dict["unchanged"] = unchanged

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
        changed = d.pop("changed", UNSET)

        unavailable = d.pop("unavailable", UNSET)

        unchanged = d.pop("unchanged", UNSET)

        put_workloads_config_by_query_response_counts_the_workloads_the_filter_matched_by_what_happened_to_each = cls(
            changed=changed,
            unavailable=unavailable,
            unchanged=unchanged,
        )

        put_workloads_config_by_query_response_counts_the_workloads_the_filter_matched_by_what_happened_to_each.additional_properties = d
        return put_workloads_config_by_query_response_counts_the_workloads_the_filter_matched_by_what_happened_to_each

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
