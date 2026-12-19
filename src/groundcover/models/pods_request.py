from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
        ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
    )


T = TypeVar("T", bound="PodsRequest")


@_attrs_define
class PodsRequest:
    """
    Attributes:
        clusters (list[str] | Unset):
        end (datetime.datetime | Unset):
        include_active (bool | Unset):
        include_deleted (bool | Unset):
        limit (int | Unset):
        name_filter (str | Unset):
        namespaces (list[str] | Unset):
        node_names (list[str] | Unset):
        order (str | Unset):
        skip (int | Unset):
        sort_by (str | Unset):
        sources (list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset):
        start (datetime.datetime | Unset):
        statuses (list[str] | Unset):
        workload_names (list[str] | Unset):
    """

    clusters: list[str] | Unset = UNSET
    end: datetime.datetime | Unset = UNSET
    include_active: bool | Unset = UNSET
    include_deleted: bool | Unset = UNSET
    limit: int | Unset = UNSET
    name_filter: str | Unset = UNSET
    namespaces: list[str] | Unset = UNSET
    node_names: list[str] | Unset = UNSET
    order: str | Unset = UNSET
    skip: int | Unset = UNSET
    sort_by: str | Unset = UNSET
    sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
    start: datetime.datetime | Unset = UNSET
    statuses: list[str] | Unset = UNSET
    workload_names: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clusters: list[str] | Unset = UNSET
        if not isinstance(self.clusters, Unset):
            clusters = self.clusters

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        include_active = self.include_active

        include_deleted = self.include_deleted

        limit = self.limit

        name_filter = self.name_filter

        namespaces: list[str] | Unset = UNSET
        if not isinstance(self.namespaces, Unset):
            namespaces = self.namespaces

        node_names: list[str] | Unset = UNSET
        if not isinstance(self.node_names, Unset):
            node_names = self.node_names

        order = self.order

        skip = self.skip

        sort_by = self.sort_by

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        statuses: list[str] | Unset = UNSET
        if not isinstance(self.statuses, Unset):
            statuses = self.statuses

        workload_names: list[str] | Unset = UNSET
        if not isinstance(self.workload_names, Unset):
            workload_names = self.workload_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clusters is not UNSET:
            field_dict["clusters"] = clusters
        if end is not UNSET:
            field_dict["end"] = end
        if include_active is not UNSET:
            field_dict["includeActive"] = include_active
        if include_deleted is not UNSET:
            field_dict["includeDeleted"] = include_deleted
        if limit is not UNSET:
            field_dict["limit"] = limit
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if namespaces is not UNSET:
            field_dict["namespaces"] = namespaces
        if node_names is not UNSET:
            field_dict["nodeNames"] = node_names
        if order is not UNSET:
            field_dict["order"] = order
        if skip is not UNSET:
            field_dict["skip"] = skip
        if sort_by is not UNSET:
            field_dict["sortBy"] = sort_by
        if sources is not UNSET:
            field_dict["sources"] = sources
        if start is not UNSET:
            field_dict["start"] = start
        if statuses is not UNSET:
            field_dict["statuses"] = statuses
        if workload_names is not UNSET:
            field_dict["workloadNames"] = workload_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition_specifies_a_search_condition_based_on_a_column_and_filters import (
            ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters,
        )

        d = dict(src_dict)
        clusters = cast(list[str], d.pop("clusters", UNSET))

        _end = d.pop("end", UNSET)
        end: datetime.datetime | Unset
        if isinstance(_end, Unset) or _end is None:
            end = UNSET
        else:
            end = parse_datetime(_end)

        include_active = d.pop("includeActive", UNSET)

        include_deleted = d.pop("includeDeleted", UNSET)

        limit = d.pop("limit", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        namespaces = cast(list[str], d.pop("namespaces", UNSET))

        node_names = cast(list[str], d.pop("nodeNames", UNSET))

        order = d.pop("order", UNSET)

        skip = d.pop("skip", UNSET)

        sort_by = d.pop("sortBy", UNSET)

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

        statuses = cast(list[str], d.pop("statuses", UNSET))

        workload_names = cast(list[str], d.pop("workloadNames", UNSET))

        pods_request = cls(
            clusters=clusters,
            end=end,
            include_active=include_active,
            include_deleted=include_deleted,
            limit=limit,
            name_filter=name_filter,
            namespaces=namespaces,
            node_names=node_names,
            order=order,
            skip=skip,
            sort_by=sort_by,
            sources=sources,
            start=start,
            statuses=statuses,
            workload_names=workload_names,
        )

        pods_request.additional_properties = d
        return pods_request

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
