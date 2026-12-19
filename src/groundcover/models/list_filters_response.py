from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ListFiltersResponse")


@_attrs_define
class ListFiltersResponse:
    """
    Attributes:
        clusters (list[str] | Unset):
        env_types (list[str] | Unset):
        envs (list[str] | Unset):
    """

    clusters: list[str] | Unset = UNSET
    env_types: list[str] | Unset = UNSET
    envs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clusters: list[str] | Unset = UNSET
        if not isinstance(self.clusters, Unset):
            clusters = self.clusters

        env_types: list[str] | Unset = UNSET
        if not isinstance(self.env_types, Unset):
            env_types = self.env_types

        envs: list[str] | Unset = UNSET
        if not isinstance(self.envs, Unset):
            envs = self.envs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clusters is not UNSET:
            field_dict["clusters"] = clusters
        if env_types is not UNSET:
            field_dict["env_types"] = env_types
        if envs is not UNSET:
            field_dict["envs"] = envs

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
        clusters = cast(list[str], d.pop("clusters", UNSET))

        env_types = cast(list[str], d.pop("env_types", UNSET))

        envs = cast(list[str], d.pop("envs", UNSET))

        list_filters_response = cls(
            clusters=clusters,
            env_types=env_types,
            envs=envs,
        )

        list_filters_response.additional_properties = d
        return list_filters_response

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
