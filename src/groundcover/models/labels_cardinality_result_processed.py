from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LabelsCardinalityResultProcessed")


@_attrs_define
class LabelsCardinalityResultProcessed:
    """
    Attributes:
        cardinality (int): The approximate number of distinct values.
        key (str): The label key.
        values (list[str]): Up to limitPerKey of the label's values, in no particular order.
    """

    cardinality: int
    key: str
    values: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardinality = self.cardinality

        key = self.key

        values = self.values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cardinality": cardinality,
                "key": key,
                "values": values,
            }
        )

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
        cardinality = d.pop("cardinality")

        key = d.pop("key")

        values = cast(list[str], d.pop("values"))

        labels_cardinality_result_processed = cls(
            cardinality=cardinality,
            key=key,
            values=values,
        )

        labels_cardinality_result_processed.additional_properties = d
        return labels_cardinality_result_processed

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
