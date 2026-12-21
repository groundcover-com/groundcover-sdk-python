from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="IngestionKeyResult")


@_attrs_define
class IngestionKeyResult:
    """
    Attributes:
        cluster (str | Unset): The cluster the key is limited to. Absent when the key works for every cluster.
        created_by (str | Unset):
        env (None | str | Unset): The env the key is limited to, which may be empty. Absent when the key works for every
            env.
        id (str | Unset):
        key (str | Unset):
        name (str | Unset):
        remote_config (bool | Unset):
        tags (list[str] | Unset):
        type_ (str | Unset):
    """

    cluster: str | Unset = UNSET
    created_by: str | Unset = UNSET
    env: None | str | Unset = UNSET
    id: str | Unset = UNSET
    key: str | Unset = UNSET
    name: str | Unset = UNSET
    remote_config: bool | Unset = UNSET
    tags: list[str] | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        created_by = self.created_by

        env: None | str | Unset
        if isinstance(self.env, Unset):
            env = UNSET
        else:
            env = self.env

        id = self.id

        key = self.key

        name = self.name

        remote_config = self.remote_config

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if env is not UNSET:
            field_dict["env"] = env
        if id is not UNSET:
            field_dict["id"] = id
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if remote_config is not UNSET:
            field_dict["remoteConfig"] = remote_config
        if tags is not UNSET:
            field_dict["tags"] = tags
        if type_ is not UNSET:
            field_dict["type"] = type_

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
        cluster = d.pop("cluster", UNSET)

        created_by = d.pop("createdBy", UNSET)

        def _parse_env(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        env = _parse_env(d.pop("env", UNSET))

        id = d.pop("id", UNSET)

        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        remote_config = d.pop("remoteConfig", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        type_ = d.pop("type", UNSET)

        ingestion_key_result = cls(
            cluster=cluster,
            created_by=created_by,
            env=env,
            id=id,
            key=key,
            name=name,
            remote_config=remote_config,
            tags=tags,
            type_=type_,
        )

        ingestion_key_result.additional_properties = d
        return ingestion_key_result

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
