from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role_defaults_is_the_access_a_policys_role_grants_when_the_policy_has_no_override_for_the_feature_additional_property import (
    RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeatureAdditionalProperty,
)

T = TypeVar("T", bound="RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeature")


@_attrs_define
class RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeature:
    """ """

    additional_properties: dict[
        str, RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeatureAdditionalProperty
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
        role_defaults_is_the_access_a_policys_role_grants_when_the_policy_has_no_override_for_the_feature = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeatureAdditionalProperty(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        role_defaults_is_the_access_a_policys_role_grants_when_the_policy_has_no_override_for_the_feature.additional_properties = additional_properties
        return role_defaults_is_the_access_a_policys_role_grants_when_the_policy_has_no_override_for_the_feature

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeatureAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: RoleDefaultsIsTheAccessAPolicysRoleGrantsWhenThePolicyHasNoOverrideForTheFeatureAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
