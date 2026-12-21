from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PutWorkloadsConfigByQueryRequestSetsAutoInfraOnEveryWorkloadAFilterMatchesNow")


@_attrs_define
class PutWorkloadsConfigByQueryRequestSetsAutoInfraOnEveryWorkloadAFilterMatchesNow:
    """
    Attributes:
        enabled (bool): Whether Autonomous Infrastructure manages the matched workloads' resources.
        query (str): gcQL filter over `_from autonomous_infra`, with no pipes: the AutoInfra table's filter. `*` matches
            every workload.
    """

    enabled: bool
    query: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        query = self.query

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "query": query,
            }
        )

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
        enabled = d.pop("enabled")

        query = d.pop("query")

        put_workloads_config_by_query_request_sets_auto_infra_on_every_workload_a_filter_matches_now = cls(
            enabled=enabled,
            query=query,
        )

        put_workloads_config_by_query_request_sets_auto_infra_on_every_workload_a_filter_matches_now.additional_properties = d
        return put_workloads_config_by_query_request_sets_auto_infra_on_every_workload_a_filter_matches_now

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
