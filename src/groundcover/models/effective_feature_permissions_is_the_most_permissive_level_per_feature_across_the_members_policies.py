from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies_additional_property import (
    EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPoliciesAdditionalProperty,
)

T = TypeVar("T", bound="EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies")


@_attrs_define
class EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies:
    """ """

    additional_properties: dict[
        str, EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPoliciesAdditionalProperty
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
        effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPoliciesAdditionalProperty(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies.additional_properties = additional_properties
        return effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPoliciesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPoliciesAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
