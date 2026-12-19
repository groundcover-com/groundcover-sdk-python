from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.grouped_row_checks_settings import GroupedRowChecksSettings
    from ..models.unified_free_text_settings import UnifiedFreeTextSettings


T = TypeVar("T", bound="SearchSettingsAreOneBackendsSearchBehaviorOptions")


@_attrs_define
class SearchSettingsAreOneBackendsSearchBehaviorOptions:
    """
    Attributes:
        grouped_row_checks (GroupedRowChecksSettings | Unset): GroupedRowChecksSettings moves the exact comparisons of
            filters that carry a text-index
            prefilter into one identity() per AND. ClickHouse then counts them as one condition
            toward the 32-element limit (26.8 and earlier) for combining skip indexes across OR, so
            the prefilters keep pruning. Results don't change.
        unified_free_text (UnifiedFreeTextSettings | Unset): UnifiedFreeTextSettings widens each signal's free-text
            search to its string_attributes
            and string_tags values. It takes effect only where the signal's text indexes cover the
            query range.
    """

    grouped_row_checks: GroupedRowChecksSettings | Unset = UNSET
    unified_free_text: UnifiedFreeTextSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grouped_row_checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grouped_row_checks, Unset):
            grouped_row_checks = self.grouped_row_checks.to_dict()

        unified_free_text: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unified_free_text, Unset):
            unified_free_text = self.unified_free_text.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if grouped_row_checks is not UNSET:
            field_dict["groupedRowChecks"] = grouped_row_checks
        if unified_free_text is not UNSET:
            field_dict["unifiedFreeText"] = unified_free_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.grouped_row_checks_settings import GroupedRowChecksSettings
        from ..models.unified_free_text_settings import UnifiedFreeTextSettings

        d = dict(src_dict)
        _grouped_row_checks = d.pop("groupedRowChecks", UNSET)
        grouped_row_checks: GroupedRowChecksSettings | Unset
        if isinstance(_grouped_row_checks, Unset) or _grouped_row_checks is None:
            grouped_row_checks = UNSET
        else:
            grouped_row_checks = GroupedRowChecksSettings.from_dict(_grouped_row_checks)

        _unified_free_text = d.pop("unifiedFreeText", UNSET)
        unified_free_text: UnifiedFreeTextSettings | Unset
        if isinstance(_unified_free_text, Unset) or _unified_free_text is None:
            unified_free_text = UNSET
        else:
            unified_free_text = UnifiedFreeTextSettings.from_dict(_unified_free_text)

        search_settings_are_one_backends_search_behavior_options = cls(
            grouped_row_checks=grouped_row_checks,
            unified_free_text=unified_free_text,
        )

        search_settings_are_one_backends_search_behavior_options.additional_properties = d
        return search_settings_are_one_backends_search_behavior_options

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
