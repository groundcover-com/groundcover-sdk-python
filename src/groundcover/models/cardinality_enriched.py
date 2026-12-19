from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CardinalityEnriched")


@_attrs_define
class CardinalityEnriched:
    """
    Attributes:
        description (str | Unset):
        keys (list[str] | Unset):
        name (str | Unset):
        percentage (float | Unset):
        type_ (str | Unset):
        unit (str | Unset):
        value (int | Unset):
    """

    description: str | Unset = UNSET
    keys: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    percentage: float | Unset = UNSET
    type_: str | Unset = UNSET
    unit: str | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        keys: list[str] | Unset = UNSET
        if not isinstance(self.keys, Unset):
            keys = self.keys

        name = self.name

        percentage = self.percentage

        type_ = self.type_

        unit = self.unit

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if keys is not UNSET:
            field_dict["keys"] = keys
        if name is not UNSET:
            field_dict["name"] = name
        if percentage is not UNSET:
            field_dict["percentage"] = percentage
        if type_ is not UNSET:
            field_dict["type"] = type_
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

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
        description = d.pop("description", UNSET)

        keys = cast(list[str], d.pop("keys", UNSET))

        name = d.pop("name", UNSET)

        percentage = d.pop("percentage", UNSET)

        type_ = d.pop("type", UNSET)

        unit = d.pop("unit", UNSET)

        value = d.pop("value", UNSET)

        cardinality_enriched = cls(
            description=description,
            keys=keys,
            name=name,
            percentage=percentage,
            type_=type_,
            unit=unit,
            value=value,
        )

        cardinality_enriched.additional_properties = d
        return cardinality_enriched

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
