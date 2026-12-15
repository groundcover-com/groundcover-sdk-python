from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="AICategoryCommand")


@_attrs_define
class AICategoryCommand:
    """
    Attributes:
        expected_catalog_revision (str):
        request_id (str):
        description (str | Unset):
        label (str | Unset):
        locked (bool | Unset):
        source_category_ids (list[str] | Unset):
        target_category_id (str | Unset):
    """

    expected_catalog_revision: str
    request_id: str
    description: str | Unset = UNSET
    label: str | Unset = UNSET
    locked: bool | Unset = UNSET
    source_category_ids: list[str] | Unset = UNSET
    target_category_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expected_catalog_revision = self.expected_catalog_revision

        request_id = self.request_id

        description = self.description

        label = self.label

        locked = self.locked

        source_category_ids: list[str] | Unset = UNSET
        if not isinstance(self.source_category_ids, Unset):
            source_category_ids = self.source_category_ids

        target_category_id = self.target_category_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expectedCatalogRevision": expected_catalog_revision,
                "requestId": request_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if label is not UNSET:
            field_dict["label"] = label
        if locked is not UNSET:
            field_dict["locked"] = locked
        if source_category_ids is not UNSET:
            field_dict["sourceCategoryIds"] = source_category_ids
        if target_category_id is not UNSET:
            field_dict["targetCategoryId"] = target_category_id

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
        expected_catalog_revision = d.pop("expectedCatalogRevision")

        request_id = d.pop("requestId")

        description = d.pop("description", UNSET)

        label = d.pop("label", UNSET)

        locked = d.pop("locked", UNSET)

        source_category_ids = cast(list[str], d.pop("sourceCategoryIds", UNSET))

        target_category_id = d.pop("targetCategoryId", UNSET)

        ai_category_command = cls(
            expected_catalog_revision=expected_catalog_revision,
            request_id=request_id,
            description=description,
            label=label,
            locked=locked,
            source_category_ids=source_category_ids,
            target_category_id=target_category_id,
        )

        ai_category_command.additional_properties = d
        return ai_category_command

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
