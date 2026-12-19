from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.entitiy_search_response_categories_has_more import EntitiySearchResponseCategoriesHasMore
    from ..models.entity_search_result_item import EntitySearchResultItem


T = TypeVar("T", bound="EntitiySearchResponse")


@_attrs_define
class EntitiySearchResponse:
    """
    Attributes:
        categories_has_more (EntitiySearchResponseCategoriesHasMore | Unset):
        items (list[EntitySearchResultItem] | Unset):
    """

    categories_has_more: EntitiySearchResponseCategoriesHasMore | Unset = UNSET
    items: list[EntitySearchResultItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        categories_has_more: dict[str, Any] | Unset = UNSET
        if not isinstance(self.categories_has_more, Unset):
            categories_has_more = self.categories_has_more.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if categories_has_more is not UNSET:
            field_dict["categoriesHasMore"] = categories_has_more
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entitiy_search_response_categories_has_more import EntitiySearchResponseCategoriesHasMore
        from ..models.entity_search_result_item import EntitySearchResultItem

        d = dict(src_dict)
        _categories_has_more = d.pop("categoriesHasMore", UNSET)
        categories_has_more: EntitiySearchResponseCategoriesHasMore | Unset
        if isinstance(_categories_has_more, Unset) or _categories_has_more is None:
            categories_has_more = UNSET
        else:
            categories_has_more = EntitiySearchResponseCategoriesHasMore.from_dict(_categories_has_more)

        _items = d.pop("items", UNSET)
        items: list[EntitySearchResultItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = EntitySearchResultItem.from_dict(items_item_data)

                items.append(items_item)

        entitiy_search_response = cls(
            categories_has_more=categories_has_more,
            items=items,
        )

        entitiy_search_response.additional_properties = d
        return entitiy_search_response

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
