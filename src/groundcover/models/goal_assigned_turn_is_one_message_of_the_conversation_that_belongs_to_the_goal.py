from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item import (
        GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem,
    )


T = TypeVar("T", bound="GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal")


@_attrs_define
class GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal:
    """
    Attributes:
        source_refs (list[GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem]):
        turn_id (str):
    """

    source_refs: list[GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem]
    turn_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_refs = []
        for source_refs_item_data in self.source_refs:
            source_refs_item = source_refs_item_data.to_dict()
            source_refs.append(source_refs_item)

        turn_id = self.turn_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceRefs": source_refs,
                "turnId": turn_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item import (
            GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem,
        )

        d = dict(src_dict)
        source_refs = []
        _source_refs = d.pop("sourceRefs")
        for source_refs_item_data in _source_refs:
            source_refs_item = GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem.from_dict(
                source_refs_item_data
            )

            source_refs.append(source_refs_item)

        turn_id = d.pop("turnId")

        goal_assigned_turn_is_one_message_of_the_conversation_that_belongs_to_the_goal = cls(
            source_refs=source_refs,
            turn_id=turn_id,
        )

        goal_assigned_turn_is_one_message_of_the_conversation_that_belongs_to_the_goal.additional_properties = d
        return goal_assigned_turn_is_one_message_of_the_conversation_that_belongs_to_the_goal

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
