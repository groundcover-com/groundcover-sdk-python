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
    from ..models.k8s_object import K8SObject


T = TypeVar("T", bound="GetContextEventsParams")


@_attrs_define
class GetContextEventsParams:
    """
    Attributes:
        end (datetime.datetime | Unset):
        k8sobjects (list[K8SObject] | Unset):
        node_name (str | Unset):
        sort_by (str | Unset):
        sort_order (str | Unset):
        sources (list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset):
        start (datetime.datetime | Unset):
    """

    end: datetime.datetime | Unset = UNSET
    k8sobjects: list[K8SObject] | Unset = UNSET
    node_name: str | Unset = UNSET
    sort_by: str | Unset = UNSET
    sort_order: str | Unset = UNSET
    sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
    start: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        k8sobjects: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.k8sobjects, Unset):
            k8sobjects = []
            for k8sobjects_item_data in self.k8sobjects:
                k8sobjects_item = k8sobjects_item_data.to_dict()
                k8sobjects.append(k8sobjects_item)

        node_name = self.node_name

        sort_by = self.sort_by

        sort_order = self.sort_order

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end is not UNSET:
            field_dict["end"] = end
        if k8sobjects is not UNSET:
            field_dict["k8sobjects"] = k8sobjects
        if node_name is not UNSET:
            field_dict["nodeName"] = node_name
        if sort_by is not UNSET:
            field_dict["sortBy"] = sort_by
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if sources is not UNSET:
            field_dict["sources"] = sources
        if start is not UNSET:
            field_dict["start"] = start

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
            ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
        )
        from ..models.k8s_object import K8SObject

        d = dict(src_dict)
        _end = d.pop("end", UNSET)
        end: datetime.datetime | Unset
        if isinstance(_end, Unset) or _end is None:
            end = UNSET
        else:
            end = parse_datetime(_end)

        _k8sobjects = d.pop("k8sobjects", UNSET)
        k8sobjects: list[K8SObject] | Unset = UNSET
        if _k8sobjects is not UNSET:
            k8sobjects = []
            for k8sobjects_item_data in _k8sobjects:
                k8sobjects_item = K8SObject.from_dict(k8sobjects_item_data)

                k8sobjects.append(k8sobjects_item)

        node_name = d.pop("nodeName", UNSET)

        sort_by = d.pop("sortBy", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        _sources = d.pop("sources", UNSET)
        sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters.from_dict(sources_item_data)

                sources.append(sources_item)

        _start = d.pop("start", UNSET)
        start: datetime.datetime | Unset
        if isinstance(_start, Unset) or _start is None:
            start = UNSET
        else:
            start = parse_datetime(_start)

        get_context_events_params = cls(
            end=end,
            k8sobjects=k8sobjects,
            node_name=node_name,
            sort_by=sort_by,
            sort_order=sort_order,
            sources=sources,
            start=start,
        )

        get_context_events_params.additional_properties = d
        return get_context_events_params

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
