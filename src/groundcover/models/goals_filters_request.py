from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column_defines_a_searchable_column_and_its_properties import (
        ColumnDefinesASearchableColumnAndItsProperties,
    )
    from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
        ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
    )


T = TypeVar("T", bound="GoalsFiltersRequest")


@_attrs_define
class GoalsFiltersRequest:
    """goalsFiltersRequest counts the values of each required field on the visible
    goals that match Sources and Query, with Query's conditions on that field
    removed. Sources filter every field in full, as in the sibling filters routes.

        Attributes:
            end (datetime.datetime): End time of the request range
            start (datetime.datetime): Start time of the request range
            limit_per_category (int | Unset): LimitPerCategory is the number of values per field: 50 when 0, at most 50.
            query (str | Unset): Query is the goal list's gcQL filter; pipes are not supported yet. Free text searches the
                goal title as the other search routes do: each word matches a whole word of the title and a quoted phrase must
                also appear in it, ignoring case; title is also a filter field, where title:"..." is an exact match and
                title:*word* a case-insensitive LIKE. Each other term names a known field (a goal field, a short judgment field
                such as outcome, or <evalKey>.<fieldKey>).
                A value of an enum or boolean Eval field must be one of its options.
                The goal time field is timestamp; _time is not accepted.
                The request window is [start, end): end is exclusive.
                The values of a field are counted without the query's conditions on that field, so an unselected value stays
                listed.
            required (list[ColumnDefinesASearchableColumnAndItsProperties] | Unset): Required lists the fields to count, at
                most 20; only key is read. A field
                is one that goals/autocomplete suggests without a prefix.
            sources (list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset): Page-level conditions, ANDed
                with query; same fields and rules as query.
    """

    end: datetime.datetime
    start: datetime.datetime
    limit_per_category: int | Unset = UNSET
    query: str | Unset = UNSET
    required: list[ColumnDefinesASearchableColumnAndItsProperties] | Unset = UNSET
    sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end.isoformat()

        start = self.start.isoformat()

        limit_per_category = self.limit_per_category

        query = self.query

        required: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.required, Unset):
            required = []
            for required_item_data in self.required:
                required_item = required_item_data.to_dict()
                required.append(required_item)

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end": end,
                "start": start,
            }
        )
        if limit_per_category is not UNSET:
            field_dict["limitPerCategory"] = limit_per_category
        if query is not UNSET:
            field_dict["query"] = query
        if required is not UNSET:
            field_dict["required"] = required
        if sources is not UNSET:
            field_dict["sources"] = sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column_defines_a_searchable_column_and_its_properties import (
            ColumnDefinesASearchableColumnAndItsProperties,
        )
        from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
            ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
        )

        d = dict(src_dict)
        end = parse_datetime(d.pop("end"))

        start = parse_datetime(d.pop("start"))

        limit_per_category = d.pop("limitPerCategory", UNSET)

        query = d.pop("query", UNSET)

        _required = d.pop("required", UNSET)
        required: list[ColumnDefinesASearchableColumnAndItsProperties] | Unset = UNSET
        if _required is not UNSET:
            required = []
            for required_item_data in _required:
                required_item = ColumnDefinesASearchableColumnAndItsProperties.from_dict(required_item_data)

                required.append(required_item)

        _sources = d.pop("sources", UNSET)
        sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters.from_dict(sources_item_data)

                sources.append(sources_item)

        goals_filters_request = cls(
            end=end,
            start=start,
            limit_per_category=limit_per_category,
            query=query,
            required=required,
            sources=sources,
        )

        goals_filters_request.additional_properties = d
        return goals_filters_request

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
