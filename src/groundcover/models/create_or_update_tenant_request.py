from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CreateOrUpdateTenantRequest")


@_attrs_define
class CreateOrUpdateTenantRequest:
    """
    Attributes:
        approved_domains (list[str] | Unset):
        auto_join (bool | Unset):
        tenant_name (str | Unset):
    """

    approved_domains: list[str] | Unset = UNSET
    auto_join: bool | Unset = UNSET
    tenant_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approved_domains: list[str] | Unset = UNSET
        if not isinstance(self.approved_domains, Unset):
            approved_domains = self.approved_domains

        auto_join = self.auto_join

        tenant_name = self.tenant_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if approved_domains is not UNSET:
            field_dict["approvedDomains"] = approved_domains
        if auto_join is not UNSET:
            field_dict["autoJoin"] = auto_join
        if tenant_name is not UNSET:
            field_dict["tenantName"] = tenant_name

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
        approved_domains = cast(list[str], d.pop("approvedDomains", UNSET))

        auto_join = d.pop("autoJoin", UNSET)

        tenant_name = d.pop("tenantName", UNSET)

        create_or_update_tenant_request = cls(
            approved_domains=approved_domains,
            auto_join=auto_join,
            tenant_name=tenant_name,
        )

        create_or_update_tenant_request.additional_properties = d
        return create_or_update_tenant_request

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
