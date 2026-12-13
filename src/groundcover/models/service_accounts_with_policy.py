from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.advanced_data_scope_defines_fine_grained_data_scoping_rules import (
        AdvancedDataScopeDefinesFineGrainedDataScopingRules,
    )
    from ..models.permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default import (
        PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault,
    )
    from ..models.service_account_policy_ref import ServiceAccountPolicyRef


T = TypeVar("T", bound="ServiceAccountsWithPolicy")


@_attrs_define
class ServiceAccountsWithPolicy:
    """
    Attributes:
        created_by (str | Unset): Email of the user who created the service account.
        creation_date (datetime.datetime | Unset): Timestamp when the service account was created.
            Format: date-time
        data_scope (AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset):
        deleted (bool | Unset): Indicates if the service account has been marked for deletion.
        email (str | Unset): The email address of the service account.
        feature_permissions (PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault |
            Unset):
        last_active (datetime.datetime | Unset): Timestamp of the last activity detected for this service account.
        name (str | Unset): The name of the service account.
        policies (list[ServiceAccountPolicyRef] | Unset): Policies assigned to the service account.
        role_type (str | Unset): The highest role across the policies. Only returned when getting a single service
            account.
        service_account_id (str | Unset): The UUID of the service account.
    """

    created_by: str | Unset = UNSET
    creation_date: datetime.datetime | Unset = UNSET
    data_scope: AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset = UNSET
    deleted: bool | Unset = UNSET
    email: str | Unset = UNSET
    feature_permissions: PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault | Unset = (
        UNSET
    )
    last_active: datetime.datetime | Unset = UNSET
    name: str | Unset = UNSET
    policies: list[ServiceAccountPolicyRef] | Unset = UNSET
    role_type: str | Unset = UNSET
    service_account_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by = self.created_by

        creation_date: str | Unset = UNSET
        if not isinstance(self.creation_date, Unset):
            creation_date = self.creation_date.isoformat()

        data_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_scope, Unset):
            data_scope = self.data_scope.to_dict()

        deleted = self.deleted

        email = self.email

        feature_permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feature_permissions, Unset):
            feature_permissions = self.feature_permissions.to_dict()

        last_active: str | Unset = UNSET
        if not isinstance(self.last_active, Unset):
            last_active = self.last_active.isoformat()

        name = self.name

        policies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.policies, Unset):
            policies = []
            for policies_item_data in self.policies:
                policies_item = policies_item_data.to_dict()
                policies.append(policies_item)

        role_type = self.role_type

        service_account_id = self.service_account_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if creation_date is not UNSET:
            field_dict["creationDate"] = creation_date
        if data_scope is not UNSET:
            field_dict["dataScope"] = data_scope
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if email is not UNSET:
            field_dict["email"] = email
        if feature_permissions is not UNSET:
            field_dict["featurePermissions"] = feature_permissions
        if last_active is not UNSET:
            field_dict["lastActive"] = last_active
        if name is not UNSET:
            field_dict["name"] = name
        if policies is not UNSET:
            field_dict["policies"] = policies
        if role_type is not UNSET:
            field_dict["roleType"] = role_type
        if service_account_id is not UNSET:
            field_dict["serviceAccountId"] = service_account_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.advanced_data_scope_defines_fine_grained_data_scoping_rules import (
            AdvancedDataScopeDefinesFineGrainedDataScopingRules,
        )
        from ..models.permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default import (
            PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault,
        )
        from ..models.service_account_policy_ref import ServiceAccountPolicyRef

        d = dict(src_dict)
        created_by = d.pop("createdBy", UNSET)

        _creation_date = d.pop("creationDate", UNSET)
        creation_date: datetime.datetime | Unset
        if isinstance(_creation_date, Unset) or _creation_date is None:
            creation_date = UNSET
        else:
            creation_date = parse_datetime(_creation_date)

        _data_scope = d.pop("dataScope", UNSET)
        data_scope: AdvancedDataScopeDefinesFineGrainedDataScopingRules | Unset
        if isinstance(_data_scope, Unset) or _data_scope is None:
            data_scope = UNSET
        else:
            data_scope = AdvancedDataScopeDefinesFineGrainedDataScopingRules.from_dict(_data_scope)

        deleted = d.pop("deleted", UNSET)

        email = d.pop("email", UNSET)

        _feature_permissions = d.pop("featurePermissions", UNSET)
        feature_permissions: PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault | Unset
        if isinstance(_feature_permissions, Unset) or _feature_permissions is None:
            feature_permissions = UNSET
        else:
            feature_permissions = (
                PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault.from_dict(
                    _feature_permissions
                )
            )

        _last_active = d.pop("lastActive", UNSET)
        last_active: datetime.datetime | Unset
        if isinstance(_last_active, Unset) or _last_active is None:
            last_active = UNSET
        else:
            last_active = parse_datetime(_last_active)

        name = d.pop("name", UNSET)

        _policies = d.pop("policies", UNSET)
        policies: list[ServiceAccountPolicyRef] | Unset = UNSET
        if _policies is not UNSET:
            policies = []
            for policies_item_data in _policies:
                policies_item = ServiceAccountPolicyRef.from_dict(policies_item_data)

                policies.append(policies_item)

        role_type = d.pop("roleType", UNSET)

        service_account_id = d.pop("serviceAccountId", UNSET)

        service_accounts_with_policy = cls(
            created_by=created_by,
            creation_date=creation_date,
            data_scope=data_scope,
            deleted=deleted,
            email=email,
            feature_permissions=feature_permissions,
            last_active=last_active,
            name=name,
            policies=policies,
            role_type=role_type,
            service_account_id=service_account_id,
        )

        service_accounts_with_policy.additional_properties = d
        return service_accounts_with_policy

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
