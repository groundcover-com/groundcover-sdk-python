from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default_additional_property import (
    PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefaultAdditionalProperty,
)

T = TypeVar("T", bound="PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault")


@_attrs_define
class PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault:
    """ """

    additional_properties: dict[
        str, PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefaultAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.value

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
        permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefaultAdditionalProperty(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default.additional_properties = additional_properties
        return permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefaultAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefaultAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
