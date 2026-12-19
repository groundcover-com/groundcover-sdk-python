from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stateful_set import StatefulSet


T = TypeVar("T", bound="StatefulSetsListResponse")


@_attrs_define
class StatefulSetsListResponse:
    """
    Attributes:
        stateful_sets (list[StatefulSet] | Unset):
    """

    stateful_sets: list[StatefulSet] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stateful_sets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.stateful_sets, Unset):
            stateful_sets = []
            for stateful_sets_item_data in self.stateful_sets:
                stateful_sets_item = stateful_sets_item_data.to_dict()
                stateful_sets.append(stateful_sets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stateful_sets is not UNSET:
            field_dict["statefulSets"] = stateful_sets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stateful_set import StatefulSet

        d = dict(src_dict)
        _stateful_sets = d.pop("statefulSets", UNSET)
        stateful_sets: list[StatefulSet] | Unset = UNSET
        if _stateful_sets is not UNSET:
            stateful_sets = []
            for stateful_sets_item_data in _stateful_sets:
                stateful_sets_item = StatefulSet.from_dict(stateful_sets_item_data)

                stateful_sets.append(stateful_sets_item)

        stateful_sets_list_response = cls(
            stateful_sets=stateful_sets,
        )

        stateful_sets_list_response.additional_properties = d
        return stateful_sets_list_response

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
