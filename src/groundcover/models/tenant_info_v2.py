from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="TenantInfoV2")


@_attrs_define
class TenantInfoV2:
    """
    Attributes:
        approved_domains (list[str] | Unset):
        auto_join (bool | Unset):
        grafana_enabled (bool | Unset):
        grafana_org_id (str | Unset):
        is_public (bool | Unset):
        joined (bool | Unset):
        org_name (str | Unset):
        pending (bool | Unset):
        tenant_name (str | Unset):
        uuid (str | Unset):
    """

    approved_domains: list[str] | Unset = UNSET
    auto_join: bool | Unset = UNSET
    grafana_enabled: bool | Unset = UNSET
    grafana_org_id: str | Unset = UNSET
    is_public: bool | Unset = UNSET
    joined: bool | Unset = UNSET
    org_name: str | Unset = UNSET
    pending: bool | Unset = UNSET
    tenant_name: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approved_domains: list[str] | Unset = UNSET
        if not isinstance(self.approved_domains, Unset):
            approved_domains = self.approved_domains

        auto_join = self.auto_join

        grafana_enabled = self.grafana_enabled

        grafana_org_id = self.grafana_org_id

        is_public = self.is_public

        joined = self.joined

        org_name = self.org_name

        pending = self.pending

        tenant_name = self.tenant_name

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if approved_domains is not UNSET:
            field_dict["ApprovedDomains"] = approved_domains
        if auto_join is not UNSET:
            field_dict["AutoJoin"] = auto_join
        if grafana_enabled is not UNSET:
            field_dict["GrafanaEnabled"] = grafana_enabled
        if grafana_org_id is not UNSET:
            field_dict["GrafanaOrgID"] = grafana_org_id
        if is_public is not UNSET:
            field_dict["IsPublic"] = is_public
        if joined is not UNSET:
            field_dict["Joined"] = joined
        if org_name is not UNSET:
            field_dict["OrgName"] = org_name
        if pending is not UNSET:
            field_dict["Pending"] = pending
        if tenant_name is not UNSET:
            field_dict["TenantName"] = tenant_name
        if uuid is not UNSET:
            field_dict["UUID"] = uuid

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
        approved_domains = cast(list[str], d.pop("ApprovedDomains", UNSET))

        auto_join = d.pop("AutoJoin", UNSET)

        grafana_enabled = d.pop("GrafanaEnabled", UNSET)

        grafana_org_id = d.pop("GrafanaOrgID", UNSET)

        is_public = d.pop("IsPublic", UNSET)

        joined = d.pop("Joined", UNSET)

        org_name = d.pop("OrgName", UNSET)

        pending = d.pop("Pending", UNSET)

        tenant_name = d.pop("TenantName", UNSET)

        uuid = d.pop("UUID", UNSET)

        tenant_info_v2 = cls(
            approved_domains=approved_domains,
            auto_join=auto_join,
            grafana_enabled=grafana_enabled,
            grafana_org_id=grafana_org_id,
            is_public=is_public,
            joined=joined,
            org_name=org_name,
            pending=pending,
            tenant_name=tenant_name,
            uuid=uuid,
        )

        tenant_info_v2.additional_properties = d
        return tenant_info_v2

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
