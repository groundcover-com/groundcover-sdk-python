from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.messaging_apis_response_item import MessagingApisResponseItem


T = TypeVar("T", bound="GetMessagingApisListResponse")


@_attrs_define
class GetMessagingApisListResponse:
    """
    Attributes:
        is_limit_reached (bool | Unset):
        resources (list[MessagingApisResponseItem] | Unset):
    """

    is_limit_reached: bool | Unset = UNSET
    resources: list[MessagingApisResponseItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_limit_reached = self.is_limit_reached

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_limit_reached is not UNSET:
            field_dict["isLimitReached"] = is_limit_reached
        if resources is not UNSET:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.messaging_apis_response_item import MessagingApisResponseItem

        d = dict(src_dict)
        is_limit_reached = d.pop("isLimitReached", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: list[MessagingApisResponseItem] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = MessagingApisResponseItem.from_dict(resources_item_data)

                resources.append(resources_item)

        get_messaging_apis_list_response = cls(
            is_limit_reached=is_limit_reached,
            resources=resources,
        )

        get_messaging_apis_list_response.additional_properties = d
        return get_messaging_apis_list_response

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
