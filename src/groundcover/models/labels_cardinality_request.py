from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
        ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
    )


T = TypeVar("T", bound="LabelsCardinalityRequest")


@_attrs_define
class LabelsCardinalityRequest:
    """
    Attributes:
        end (datetime.datetime): End of the time range. Must not be before start.
        limit_per_key (int): How many sample values to return per label. Must not be zero; more than 10 returns 10.
        name (str): The exact metric name.
        start (datetime.datetime): Start of the time range, rounded down to a day.
        filter_ (str | Unset): Case-insensitive text the label key contains.
        sources (list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset):
    """

    end: datetime.datetime
    limit_per_key: int
    name: str
    start: datetime.datetime
    filter_: str | Unset = UNSET
    sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end.isoformat()

        limit_per_key = self.limit_per_key

        name = self.name

        start = self.start.isoformat()

        filter_ = self.filter_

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
                "limitPerKey": limit_per_key,
                "name": name,
                "start": start,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if sources is not UNSET:
            field_dict["sources"] = sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
            ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
        )

        d = dict(src_dict)
        end = parse_datetime(d.pop("end"))

        limit_per_key = d.pop("limitPerKey")

        name = d.pop("name")

        start = parse_datetime(d.pop("start"))

        filter_ = d.pop("filter", UNSET)

        _sources = d.pop("sources", UNSET)
        sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters.from_dict(sources_item_data)

                sources.append(sources_item)

        labels_cardinality_request = cls(
            end=end,
            limit_per_key=limit_per_key,
            name=name,
            start=start,
            filter_=filter_,
            sources=sources,
        )

        labels_cardinality_request.additional_properties = d
        return labels_cardinality_request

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
