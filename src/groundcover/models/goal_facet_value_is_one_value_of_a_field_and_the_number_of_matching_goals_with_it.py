from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt")


@_attrs_define
class GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt:
    """
    Attributes:
        count (int):
        name (str):
        label (str | Unset): Label is the current label of a subject_id value; other fields have none.
    """

    count: int
    name: str
    label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        name = self.name

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "name": name,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label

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
        count = d.pop("count")

        name = d.pop("name")

        label = d.pop("label", UNSET)

        goal_facet_value_is_one_value_of_a_field_and_the_number_of_matching_goals_with_it = cls(
            count=count,
            name=name,
            label=label,
        )

        goal_facet_value_is_one_value_of_a_field_and_the_number_of_matching_goals_with_it.additional_properties = d
        return goal_facet_value_is_one_value_of_a_field_and_the_number_of_matching_goals_with_it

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
