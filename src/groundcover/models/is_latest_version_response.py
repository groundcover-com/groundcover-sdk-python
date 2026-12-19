from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="IsLatestVersionResponse")


@_attrs_define
class IsLatestVersionResponse:
    """
    Attributes:
        features (list[str] | Unset):
        is_latest_major_version (bool | Unset):
        is_latest_version (bool | Unset):
        version (str | Unset):
    """

    features: list[str] | Unset = UNSET
    is_latest_major_version: bool | Unset = UNSET
    is_latest_version: bool | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        is_latest_major_version = self.is_latest_major_version

        is_latest_version = self.is_latest_version

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if features is not UNSET:
            field_dict["features"] = features
        if is_latest_major_version is not UNSET:
            field_dict["isLatestMajorVersion"] = is_latest_major_version
        if is_latest_version is not UNSET:
            field_dict["isLatestVersion"] = is_latest_version
        if version is not UNSET:
            field_dict["version"] = version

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
        features = cast(list[str], d.pop("features", UNSET))

        is_latest_major_version = d.pop("isLatestMajorVersion", UNSET)

        is_latest_version = d.pop("isLatestVersion", UNSET)

        version = d.pop("version", UNSET)

        is_latest_version_response = cls(
            features=features,
            is_latest_major_version=is_latest_major_version,
            is_latest_version=is_latest_version,
            version=version,
        )

        is_latest_version_response.additional_properties = d
        return is_latest_version_response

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
