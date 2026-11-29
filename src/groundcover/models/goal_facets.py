from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.goal_facet_value_is_one_value_of_a_field_and_the_number_of_matching_goals_with_it import (
        GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt,
    )


T = TypeVar("T", bound="GoalFacets")


@_attrs_define
class GoalFacets:
    """GoalFacets maps each required field to its values, most goals first, then by
    name. Every required field is present; a field without values has an empty list.

    """

    additional_properties: dict[str, list[GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt]] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = []
            for additional_property_item_data in prop:
                additional_property_item = additional_property_item_data.to_dict()
                field_dict[prop_name].append(additional_property_item)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_facet_value_is_one_value_of_a_field_and_the_number_of_matching_goals_with_it import (
            GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt,
        )

        d = dict(src_dict)
        goal_facets = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = []
            _additional_property = prop_dict
            for additional_property_item_data in _additional_property:
                additional_property_item = GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt.from_dict(
                    additional_property_item_data
                )

                additional_property.append(additional_property_item)

            additional_properties[prop_name] = additional_property

        goal_facets.additional_properties = additional_properties
        return goal_facets

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> list[GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt]:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: list[GoalFacetValueIsOneValueOfAFieldAndTheNumberOfMatchingGoalsWithIt]
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
