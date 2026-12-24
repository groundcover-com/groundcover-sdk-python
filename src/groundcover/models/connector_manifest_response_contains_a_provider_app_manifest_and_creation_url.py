from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.connector_manifest_response_contains_a_provider_app_manifest_and_creation_url_variant import (
    ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ConnectorManifestResponseContainsAProviderAppManifestAndCreationURL")


@_attrs_define
class ConnectorManifestResponseContainsAProviderAppManifestAndCreationURL:
    """
    Attributes:
        manifest_json (str): JSON manifest for creating the provider app.
        manifest_url (str): URL that opens the provider app creation flow.
        icon_url (str | Unset):
        variant (ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant | Unset): The provider
            instance the template was built for: the requested `variant`, or the deployment
            default when the request omits it. Slack: `standard` or `gov`. Absent for providers without
            variants.
    """

    manifest_json: str
    manifest_url: str
    icon_url: str | Unset = UNSET
    variant: ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        manifest_json = self.manifest_json

        manifest_url = self.manifest_url

        icon_url = self.icon_url

        variant: str | Unset = UNSET
        if not isinstance(self.variant, Unset):
            variant = self.variant.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "manifest_json": manifest_json,
                "manifest_url": manifest_url,
            }
        )
        if icon_url is not UNSET:
            field_dict["icon_url"] = icon_url
        if variant is not UNSET:
            field_dict["variant"] = variant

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
        manifest_json = d.pop("manifest_json")

        manifest_url = d.pop("manifest_url")

        icon_url = d.pop("icon_url", UNSET)

        _variant = d.pop("variant", UNSET)
        variant: ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant | Unset
        if isinstance(_variant, Unset) or _variant is None:
            variant = UNSET
        else:
            variant = ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant(_variant)

        connector_manifest_response_contains_a_provider_app_manifest_and_creation_url = cls(
            manifest_json=manifest_json,
            manifest_url=manifest_url,
            icon_url=icon_url,
            variant=variant,
        )

        connector_manifest_response_contains_a_provider_app_manifest_and_creation_url.additional_properties = d
        return connector_manifest_response_contains_a_provider_app_manifest_and_creation_url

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
