from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="AICategory")


@_attrs_define
class AICategory:
    """
    Attributes:
        category_id (str):
        description (str):
        label (str):
        locked (bool):
        parent_category_id (str | Unset):
    """

    category_id: str
    description: str
    label: str
    locked: bool
    parent_category_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category_id = self.category_id

        description = self.description

        label = self.label

        locked = self.locked

        parent_category_id = self.parent_category_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "categoryId": category_id,
                "description": description,
                "label": label,
                "locked": locked,
            }
        )
        if parent_category_id is not UNSET:
            field_dict["parentCategoryId"] = parent_category_id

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
        category_id = d.pop("categoryId")

        description = d.pop("description")

        label = d.pop("label")

        locked = d.pop("locked")

        parent_category_id = d.pop("parentCategoryId", UNSET)

        ai_category = cls(
            category_id=category_id,
            description=description,
            label=label,
            locked=locked,
            parent_category_id=parent_category_id,
        )

        ai_category.additional_properties = d
        return ai_category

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
