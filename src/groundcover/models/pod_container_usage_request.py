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


T = TypeVar("T", bound="PodContainerUsageRequest")


@_attrs_define
class PodContainerUsageRequest:
    """
    Attributes:
        bucket_duration_seconds (int | Unset):
        bucket_resolution (str | Unset):
        container_name (str | Unset):
        end (datetime.datetime | Unset):
        namespace (str | Unset):
        pod_name (str | Unset):
        sources (list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset):
        start (datetime.datetime | Unset):
    """

    bucket_duration_seconds: int | Unset = UNSET
    bucket_resolution: str | Unset = UNSET
    container_name: str | Unset = UNSET
    end: datetime.datetime | Unset = UNSET
    namespace: str | Unset = UNSET
    pod_name: str | Unset = UNSET
    sources: list[ConditionSpecifiesASearchConditionBasedOnAColumnAndFilters] | Unset = UNSET
    start: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket_duration_seconds = self.bucket_duration_seconds

        bucket_resolution = self.bucket_resolution

        container_name = self.container_name

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        namespace = self.namespace

        pod_name = self.pod_name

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
        if bucket_duration_seconds is not UNSET:
            field_dict["bucketDurationSeconds"] = bucket_duration_seconds
        if bucket_resolution is not UNSET:
            field_dict["bucketResolution"] = bucket_resolution
        if container_name is not UNSET:
            field_dict["containerName"] = container_name
        if end is not UNSET:
            field_dict["end"] = end
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if pod_name is not UNSET:
            field_dict["podName"] = pod_name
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

        d = dict(src_dict)
        bucket_duration_seconds = d.pop("bucketDurationSeconds", UNSET)

        bucket_resolution = d.pop("bucketResolution", UNSET)

        container_name = d.pop("containerName", UNSET)

        _end = d.pop("end", UNSET)
        end: datetime.datetime | Unset
        if isinstance(_end, Unset) or _end is None:
            end = UNSET
        else:
            end = parse_datetime(_end)

        namespace = d.pop("namespace", UNSET)

        pod_name = d.pop("podName", UNSET)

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

        pod_container_usage_request = cls(
            bucket_duration_seconds=bucket_duration_seconds,
            bucket_resolution=bucket_resolution,
            container_name=container_name,
            end=end,
            namespace=namespace,
            pod_name=pod_name,
            sources=sources,
            start=start,
        )

        pod_container_usage_request.additional_properties = d
        return pod_container_usage_request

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
