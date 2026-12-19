from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="EntitySearchResultItem")


@_attrs_define
class EntitySearchResultItem:
    """
    Attributes:
        category (str | Unset):
        cluster (str | Unset):
        env (str | Unset):
        match_type (str | Unset):
        matched_key (str | Unset):
        matched_value (str | Unset):
        name (str | Unset):
        namespace (str | Unset):
        uid (str | Unset):
        workload (str | Unset):
    """

    category: str | Unset = UNSET
    cluster: str | Unset = UNSET
    env: str | Unset = UNSET
    match_type: str | Unset = UNSET
    matched_key: str | Unset = UNSET
    matched_value: str | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    uid: str | Unset = UNSET
    workload: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        cluster = self.cluster

        env = self.env

        match_type = self.match_type

        matched_key = self.matched_key

        matched_value = self.matched_value

        name = self.name

        namespace = self.namespace

        uid = self.uid

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if env is not UNSET:
            field_dict["env"] = env
        if match_type is not UNSET:
            field_dict["matchType"] = match_type
        if matched_key is not UNSET:
            field_dict["matchedKey"] = matched_key
        if matched_value is not UNSET:
            field_dict["matchedValue"] = matched_value
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if uid is not UNSET:
            field_dict["uid"] = uid
        if workload is not UNSET:
            field_dict["workload"] = workload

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
        category = d.pop("category", UNSET)

        cluster = d.pop("cluster", UNSET)

        env = d.pop("env", UNSET)

        match_type = d.pop("matchType", UNSET)

        matched_key = d.pop("matchedKey", UNSET)

        matched_value = d.pop("matchedValue", UNSET)

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        uid = d.pop("uid", UNSET)

        workload = d.pop("workload", UNSET)

        entity_search_result_item = cls(
            category=category,
            cluster=cluster,
            env=env,
            match_type=match_type,
            matched_key=matched_key,
            matched_value=matched_value,
            name=name,
            namespace=namespace,
            uid=uid,
            workload=workload,
        )

        entity_search_result_item.additional_properties = d
        return entity_search_result_item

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
