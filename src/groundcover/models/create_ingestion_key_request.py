from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_ingestion_key_request_type import CreateIngestionKeyRequestType
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CreateIngestionKeyRequest")


@_attrs_define
class CreateIngestionKeyRequest:
    """
    Attributes:
        name (str): The desired name for the ingestion key.
        type_ (CreateIngestionKeyRequestType): The type of the ingestion key.
        cluster (str | Unset): Limits the key to the remote configuration of this cluster, as the sensor reports its
            name. A client that uses
            the key for another cluster is refused. Leave it out to allow every cluster. Only for keys with remote
            configuration.
        env (None | str | Unset): Limits the key to the remote configuration of this env, as the sensor reports its
            name. An empty env is the env
            of a cluster installed without one. A client that uses the key for another env is refused. Leave it out to allow
            every env, including other envs whose clusters have the same name. Only for keys with remote configuration.
        remote_config (bool | Unset): Indicates whether the key is explicitly for remote configuration or not.
        tags (list[str] | Unset): A list of tags to associate with the key.
    """

    name: str
    type_: CreateIngestionKeyRequestType
    cluster: str | Unset = UNSET
    env: None | str | Unset = UNSET
    remote_config: bool | Unset = UNSET
    tags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        cluster = self.cluster

        env: None | str | Unset
        if isinstance(self.env, Unset):
            env = UNSET
        else:
            env = self.env

        remote_config = self.remote_config

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if env is not UNSET:
            field_dict["env"] = env
        if remote_config is not UNSET:
            field_dict["remoteConfig"] = remote_config
        if tags is not UNSET:
            field_dict["tags"] = tags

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
        name = d.pop("name")

        type_ = CreateIngestionKeyRequestType(d.pop("type"))

        cluster = d.pop("cluster", UNSET)

        def _parse_env(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        env = _parse_env(d.pop("env", UNSET))

        remote_config = d.pop("remoteConfig", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        create_ingestion_key_request = cls(
            name=name,
            type_=type_,
            cluster=cluster,
            env=env,
            remote_config=remote_config,
            tags=tags,
        )

        create_ingestion_key_request.additional_properties = d
        return create_ingestion_key_request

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
