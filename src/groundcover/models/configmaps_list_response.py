from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configmap import Configmap


T = TypeVar("T", bound="ConfigmapsListResponse")


@_attrs_define
class ConfigmapsListResponse:
    """
    Attributes:
        configmaps (list[Configmap] | Unset):
        total_count (int | Unset):
    """

    configmaps: list[Configmap] | Unset = UNSET
    total_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configmaps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.configmaps, Unset):
            configmaps = []
            for configmaps_item_data in self.configmaps:
                configmaps_item = configmaps_item_data.to_dict()
                configmaps.append(configmaps_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if configmaps is not UNSET:
            field_dict["configmaps"] = configmaps
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configmap import Configmap

        d = dict(src_dict)
        _configmaps = d.pop("configmaps", UNSET)
        configmaps: list[Configmap] | Unset = UNSET
        if _configmaps is not UNSET:
            configmaps = []
            for configmaps_item_data in _configmaps:
                configmaps_item = Configmap.from_dict(configmaps_item_data)

                configmaps.append(configmaps_item)

        total_count = d.pop("totalCount", UNSET)

        configmaps_list_response = cls(
            configmaps=configmaps,
            total_count=total_count,
        )

        configmaps_list_response.additional_properties = d
        return configmaps_list_response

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
