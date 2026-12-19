from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tenant_info_v2 import TenantInfoV2


T = TypeVar("T", bound="TenantsResponse")


@_attrs_define
class TenantsResponse:
    """
    Attributes:
        is_personal_org (bool | Unset):
        tenants (list[TenantInfoV2] | Unset):
    """

    is_personal_org: bool | Unset = UNSET
    tenants: list[TenantInfoV2] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_personal_org = self.is_personal_org

        tenants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tenants, Unset):
            tenants = []
            for tenants_item_data in self.tenants:
                tenants_item = tenants_item_data.to_dict()
                tenants.append(tenants_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_personal_org is not UNSET:
            field_dict["IsPersonalOrg"] = is_personal_org
        if tenants is not UNSET:
            field_dict["Tenants"] = tenants

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tenant_info_v2 import TenantInfoV2

        d = dict(src_dict)
        is_personal_org = d.pop("IsPersonalOrg", UNSET)

        _tenants = d.pop("Tenants", UNSET)
        tenants: list[TenantInfoV2] | Unset = UNSET
        if _tenants is not UNSET:
            tenants = []
            for tenants_item_data in _tenants:
                tenants_item = TenantInfoV2.from_dict(tenants_item_data)

                tenants.append(tenants_item)

        tenants_response = cls(
            is_personal_org=is_personal_org,
            tenants=tenants,
        )

        tenants_response.additional_properties = d
        return tenants_response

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
