from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ControlledBy")


@_attrs_define
class ControlledBy:
    """
    Attributes:
        api_version (str | Unset):
        block_owner_deletion (bool | Unset):
        controller (bool | Unset):
        kind (str | Unset):
        name (str | Unset):
        uid (str | Unset):
    """

    api_version: str | Unset = UNSET
    block_owner_deletion: bool | Unset = UNSET
    controller: bool | Unset = UNSET
    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    uid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_version = self.api_version

        block_owner_deletion = self.block_owner_deletion

        controller = self.controller

        kind = self.kind

        name = self.name

        uid = self.uid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_version is not UNSET:
            field_dict["apiVersion"] = api_version
        if block_owner_deletion is not UNSET:
            field_dict["blockOwnerDeletion"] = block_owner_deletion
        if controller is not UNSET:
            field_dict["controller"] = controller
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if uid is not UNSET:
            field_dict["uid"] = uid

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
        api_version = d.pop("apiVersion", UNSET)

        block_owner_deletion = d.pop("blockOwnerDeletion", UNSET)

        controller = d.pop("controller", UNSET)

        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        uid = d.pop("uid", UNSET)

        controlled_by = cls(
            api_version=api_version,
            block_owner_deletion=block_owner_deletion,
            controller=controller,
            kind=kind,
            name=name,
            uid=uid,
        )

        controlled_by.additional_properties = d
        return controlled_by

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
