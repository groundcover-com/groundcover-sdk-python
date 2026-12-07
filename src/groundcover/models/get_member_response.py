from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.advanced_data_scope_defines_fine_grained_data_scoping_rules import (
        AdvancedDataScopeDefinesFineGrainedDataScopingRules,
    )
    from ..models.effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies import (
        EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies,
    )
    from ..models.entity_policy_ref import EntityPolicyRef


T = TypeVar("T", bound="GetMemberResponse")


@_attrs_define
class GetMemberResponse:
    """
    Attributes:
        created (datetime.datetime | Unset):
        data_scope (AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset):
        email (str | Unset):
        feature_permissions (EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies |
            Unset):
        first_login (datetime.datetime | None | Unset):
        last_seen (datetime.datetime | None | Unset):
        owner (bool | Unset):
        policies (list[EntityPolicyRef] | Unset):
        role_type (str | Unset):
    """

    created: datetime.datetime | Unset = UNSET
    data_scope: AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset = UNSET
    email: str | Unset = UNSET
    feature_permissions: (
        EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies | Unset
    ) = UNSET
    first_login: datetime.datetime | None | Unset = UNSET
    last_seen: datetime.datetime | None | Unset = UNSET
    owner: bool | Unset = UNSET
    policies: list[EntityPolicyRef] | Unset = UNSET
    role_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        data_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_scope, Unset):
            data_scope = self.data_scope.to_dict()

        email = self.email

        feature_permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feature_permissions, Unset):
            feature_permissions = self.feature_permissions.to_dict()

        first_login: None | str | Unset
        if isinstance(self.first_login, Unset):
            first_login = UNSET
        elif isinstance(self.first_login, datetime.datetime):
            first_login = self.first_login.isoformat()
        else:
            first_login = self.first_login

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        elif isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        owner = self.owner

        policies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.policies, Unset):
            policies = []
            for policies_item_data in self.policies:
                policies_item = policies_item_data.to_dict()
                policies.append(policies_item)

        role_type = self.role_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created is not UNSET:
            field_dict["created"] = created
        if data_scope is not UNSET:
            field_dict["dataScope"] = data_scope
        if email is not UNSET:
            field_dict["email"] = email
        if feature_permissions is not UNSET:
            field_dict["featurePermissions"] = feature_permissions
        if first_login is not UNSET:
            field_dict["firstLogin"] = first_login
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if owner is not UNSET:
            field_dict["owner"] = owner
        if policies is not UNSET:
            field_dict["policies"] = policies
        if role_type is not UNSET:
            field_dict["roleType"] = role_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.advanced_data_scope_defines_fine_grained_data_scoping_rules import (
            AdvancedDataScopeDefinesFineGrainedDataScopingRules,
        )
        from ..models.effective_feature_permissions_is_the_most_permissive_level_per_feature_across_the_members_policies import (
            EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies,
        )
        from ..models.entity_policy_ref import EntityPolicyRef

        d = dict(src_dict)
        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset) or _created is None:
            created = UNSET
        else:
            created = parse_datetime(_created)

        _data_scope = d.pop("dataScope", UNSET)
        data_scope: AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset
        if isinstance(_data_scope, Unset) or _data_scope is None:
            data_scope = UNSET
        else:
            data_scope = AdvancedDataScopeDefinesFineGrainedDataScopingRules.from_dict(_data_scope)

        email = d.pop("email", UNSET)

        _feature_permissions = d.pop("featurePermissions", UNSET)
        feature_permissions: (
            EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies | Unset
        )
        if isinstance(_feature_permissions, Unset) or _feature_permissions is None:
            feature_permissions = UNSET
        else:
            feature_permissions = (
                EffectiveFeaturePermissionsIsTheMostPermissiveLevelPerFeatureAcrossTheMembersPolicies.from_dict(
                    _feature_permissions
                )
            )

        def _parse_first_login(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_login_type_0 = datetime.datetime.fromisoformat(data)

                return first_login_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_login = _parse_first_login(d.pop("firstLogin", UNSET))

        def _parse_last_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_seen = _parse_last_seen(d.pop("lastSeen", UNSET))

        owner = d.pop("owner", UNSET)

        _policies = d.pop("policies", UNSET)
        policies: list[EntityPolicyRef] | Unset = UNSET
        if _policies is not UNSET:
            policies = []
            for policies_item_data in _policies:
                policies_item = EntityPolicyRef.from_dict(policies_item_data)

                policies.append(policies_item)

        role_type = d.pop("roleType", UNSET)

        get_member_response = cls(
            created=created,
            data_scope=data_scope,
            email=email,
            feature_permissions=feature_permissions,
            first_login=first_login,
            last_seen=last_seen,
            owner=owner,
            policies=policies,
            role_type=role_type,
        )

        get_member_response.additional_properties = d
        return get_member_response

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
