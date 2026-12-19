from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column_defines_a_searchable_column_and_its_properties import (
        ColumnDefinesASearchableColumnAndItsProperties,
    )


T = TypeVar("T", bound="MonitorsLabelsKeysResponse")


@_attrs_define
class MonitorsLabelsKeysResponse:
    """
    Attributes:
        is_limit_reached (bool | Unset):
        keys (list[ColumnDefinesASearchableColumnAndItsProperties] | Unset):
    """

    is_limit_reached: bool | Unset = UNSET
    keys: list[ColumnDefinesASearchableColumnAndItsProperties] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_limit_reached = self.is_limit_reached

        keys: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.keys, Unset):
            keys = []
            for keys_item_data in self.keys:
                keys_item = keys_item_data.to_dict()
                keys.append(keys_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_limit_reached is not UNSET:
            field_dict["isLimitReached"] = is_limit_reached
        if keys is not UNSET:
            field_dict["keys"] = keys

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column_defines_a_searchable_column_and_its_properties import (
            ColumnDefinesASearchableColumnAndItsProperties,
        )

        d = dict(src_dict)
        is_limit_reached = d.pop("isLimitReached", UNSET)

        _keys = d.pop("keys", UNSET)
        keys: list[ColumnDefinesASearchableColumnAndItsProperties] | Unset = UNSET
        if _keys is not UNSET:
            keys = []
            for keys_item_data in _keys:
                keys_item = ColumnDefinesASearchableColumnAndItsProperties.from_dict(keys_item_data)

                keys.append(keys_item)

        monitors_labels_keys_response = cls(
            is_limit_reached=is_limit_reached,
            keys=keys,
        )

        monitors_labels_keys_response.additional_properties = d
        return monitors_labels_keys_response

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
