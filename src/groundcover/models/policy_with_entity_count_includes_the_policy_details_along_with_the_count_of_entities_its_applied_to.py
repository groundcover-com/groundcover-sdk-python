from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_scope_contains_either_simple_or_advanced_scope_definitions import (
        DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions,
    )
    from ..models.permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default import (
        PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault,
    )
    from ..models.role_map_defines_the_mapping_of_roles_to_permissions import (
        RoleMapDefinesTheMappingOfRolesToPermissions,
    )


T = TypeVar("T", bound="PolicyWithEntityCountIncludesThePolicyDetailsAlongWithTheCountOfEntitiesItsAppliedTo")


@_attrs_define
class PolicyWithEntityCountIncludesThePolicyDetailsAlongWithTheCountOfEntitiesItsAppliedTo:
    """
    Attributes:
        name (str): Name of the policy.
        claim_role (str | Unset): Optional claim role for the policy.
        created_by (str | Unset): Email of the user who created the policy.
        created_timestamp (datetime.datetime | Unset): Timestamp when the policy was created.
        data_scope (DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions | Unset):
        description (str | Unset): Optional description of the policy.
        feature_permissions (PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault |
            Unset):
        read_only (bool | Unset): Indicates if the policy is read-only (system managed).
        revision_number (int | Unset): Revision number for optimistic locking.
        role (RoleMapDefinesTheMappingOfRolesToPermissions | Unset): It is used within a Policy.
        sensitive_access (bool | Unset): Whether this policy grants access to sensitive (access-controlled) attributes.
        service_accounts (list[str] | Unset): Service account names assigned to the policy.
        tenant_uuid (str | Unset): Tenant associated with the policy.
        updated_by (str | Unset): Email of the user who last updated the policy.
        updated_timestamp (datetime.datetime | Unset): Timestamp when the policy was last updated.
        users (list[str] | Unset): User email addresses assigned to the policy.
        uuid (str | Unset): Unique identifier for the policy.
        entity_count (int | Unset): Number of entities (users/service accounts) this policy is applied to.
    """

    name: str
    claim_role: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    data_scope: DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions | Unset = UNSET
    description: str | Unset = UNSET
    feature_permissions: PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault | Unset = (
        UNSET
    )
    read_only: bool | Unset = UNSET
    revision_number: int | Unset = UNSET
    role: RoleMapDefinesTheMappingOfRolesToPermissions | Unset = UNSET
    sensitive_access: bool | Unset = UNSET
    service_accounts: list[str] | Unset = UNSET
    tenant_uuid: str | Unset = UNSET
    updated_by: str | Unset = UNSET
    updated_timestamp: datetime.datetime | Unset = UNSET
    users: list[str] | Unset = UNSET
    uuid: str | Unset = UNSET
    entity_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        claim_role = self.claim_role

        created_by = self.created_by

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        data_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_scope, Unset):
            data_scope = self.data_scope.to_dict()

        description = self.description

        feature_permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feature_permissions, Unset):
            feature_permissions = self.feature_permissions.to_dict()

        read_only = self.read_only

        revision_number = self.revision_number

        role: dict[str, Any] | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.to_dict()

        sensitive_access = self.sensitive_access

        service_accounts: list[str] | Unset = UNSET
        if not isinstance(self.service_accounts, Unset):
            service_accounts = self.service_accounts

        tenant_uuid = self.tenant_uuid

        updated_by = self.updated_by

        updated_timestamp: str | Unset = UNSET
        if not isinstance(self.updated_timestamp, Unset):
            updated_timestamp = self.updated_timestamp.isoformat()

        users: list[str] | Unset = UNSET
        if not isinstance(self.users, Unset):
            users = self.users

        uuid = self.uuid

        entity_count = self.entity_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if claim_role is not UNSET:
            field_dict["claimRole"] = claim_role
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_timestamp is not UNSET:
            field_dict["createdTimestamp"] = created_timestamp
        if data_scope is not UNSET:
            field_dict["dataScope"] = data_scope
        if description is not UNSET:
            field_dict["description"] = description
        if feature_permissions is not UNSET:
            field_dict["featurePermissions"] = feature_permissions
        if read_only is not UNSET:
            field_dict["readOnly"] = read_only
        if revision_number is not UNSET:
            field_dict["revisionNumber"] = revision_number
        if role is not UNSET:
            field_dict["role"] = role
        if sensitive_access is not UNSET:
            field_dict["sensitiveAccess"] = sensitive_access
        if service_accounts is not UNSET:
            field_dict["serviceAccounts"] = service_accounts
        if tenant_uuid is not UNSET:
            field_dict["tenantUuid"] = tenant_uuid
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by
        if updated_timestamp is not UNSET:
            field_dict["updatedTimestamp"] = updated_timestamp
        if users is not UNSET:
            field_dict["users"] = users
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if entity_count is not UNSET:
            field_dict["entityCount"] = entity_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_scope_contains_either_simple_or_advanced_scope_definitions import (
            DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions,
        )
        from ..models.permissions_on_a_policy_contains_explicit_overrides_only_a_missing_feature_uses_the_role_default import (
            PermissionsOnAPolicyContainsExplicitOverridesOnlyAMissingFeatureUsesTheRoleDefault,
        )
        from ..models.role_map_defines_the_mapping_of_roles_to_permissions import (
            RoleMapDefinesTheMappingOfRolesToPermissions,
        )

        d = dict(src_dict)
        name = d.pop("name")

        claim_role = d.pop("claimRole", UNSET)

        created_by = d.pop("createdBy", UNSET)

        _created_timestamp = d.pop("createdTimestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset) or _created_timestamp is None:
            created_timestamp = UNSET
        else:
            created_timestamp = parse_datetime(_created_timestamp)

        _data_scope = d.pop("dataScope", UNSET)
        data_scope: DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions | Unset
        if isinstance(_data_scope, Unset) or _data_scope is None:
            data_scope = UNSET
        else:
            data_scope = DataScopeContainsEitherSimpleOrAdvancedScopeDefinitions.from_dict(_data_scope)

        description = d.pop("description", UNSET)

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

        read_only = d.pop("readOnly", UNSET)

        revision_number = d.pop("revisionNumber", UNSET)

        _role = d.pop("role", UNSET)
        role: RoleMapDefinesTheMappingOfRolesToPermissions | Unset
        if isinstance(_role, Unset) or _role is None:
            role = UNSET
        else:
            role = RoleMapDefinesTheMappingOfRolesToPermissions.from_dict(_role)

        sensitive_access = d.pop("sensitiveAccess", UNSET)

        service_accounts = cast(list[str], d.pop("serviceAccounts", UNSET))

        tenant_uuid = d.pop("tenantUuid", UNSET)

        updated_by = d.pop("updatedBy", UNSET)

        _updated_timestamp = d.pop("updatedTimestamp", UNSET)
        updated_timestamp: datetime.datetime | Unset
        if isinstance(_updated_timestamp, Unset) or _updated_timestamp is None:
            updated_timestamp = UNSET
        else:
            updated_timestamp = parse_datetime(_updated_timestamp)

        users = cast(list[str], d.pop("users", UNSET))

        uuid = d.pop("uuid", UNSET)

        entity_count = d.pop("entityCount", UNSET)

        policy_with_entity_count_includes_the_policy_details_along_with_the_count_of_entities_its_applied_to = cls(
            name=name,
            claim_role=claim_role,
            created_by=created_by,
            created_timestamp=created_timestamp,
            data_scope=data_scope,
            description=description,
            feature_permissions=feature_permissions,
            read_only=read_only,
            revision_number=revision_number,
            role=role,
            sensitive_access=sensitive_access,
            service_accounts=service_accounts,
            tenant_uuid=tenant_uuid,
            updated_by=updated_by,
            updated_timestamp=updated_timestamp,
            users=users,
            uuid=uuid,
            entity_count=entity_count,
        )

        policy_with_entity_count_includes_the_policy_details_along_with_the_count_of_entities_its_applied_to.additional_properties = d
        return policy_with_entity_count_includes_the_policy_details_along_with_the_count_of_entities_its_applied_to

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
