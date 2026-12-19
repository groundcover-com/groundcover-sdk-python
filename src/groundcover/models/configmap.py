from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="Configmap")


@_attrs_define
class Configmap:
    """
    Attributes:
        cluster (str | Unset):
        creation_time (datetime.datetime | Unset):
        env (str | Unset):
        id (str | Unset):
        keys (list[str] | Unset):
        name (str | Unset):
        namespace (str | Unset):
        resource_version (str | Unset):
    """

    cluster: str | Unset = UNSET
    creation_time: datetime.datetime | Unset = UNSET
    env: str | Unset = UNSET
    id: str | Unset = UNSET
    keys: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        creation_time: str | Unset = UNSET
        if not isinstance(self.creation_time, Unset):
            creation_time = self.creation_time.isoformat()

        env = self.env

        id = self.id

        keys: list[str] | Unset = UNSET
        if not isinstance(self.keys, Unset):
            keys = self.keys

        name = self.name

        namespace = self.namespace

        resource_version = self.resource_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if env is not UNSET:
            field_dict["env"] = env
        if id is not UNSET:
            field_dict["id"] = id
        if keys is not UNSET:
            field_dict["keys"] = keys
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version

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

        _creation_time = d.pop("creationTime", UNSET)
        creation_time: datetime.datetime | Unset
        if isinstance(_creation_time, Unset) or _creation_time is None:
            creation_time = UNSET
        else:
            creation_time = parse_datetime(_creation_time)

        env = d.pop("env", UNSET)

        id = d.pop("id", UNSET)

        keys = cast(list[str], d.pop("keys", UNSET))

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        configmap = cls(
            cluster=cluster,
            creation_time=creation_time,
            env=env,
            id=id,
            keys=keys,
            name=name,
            namespace=namespace,
            resource_version=resource_version,
        )

        configmap.additional_properties = d
        return configmap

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
