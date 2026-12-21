from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.goal_assigned_activity_is_one_activity_segment_that_belongs_to_the_goal import (
        GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal,
    )
    from ..models.goal_assigned_turn_is_one_message_of_the_conversation_that_belongs_to_the_goal import (
        GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal,
    )


T = TypeVar("T", bound="GoalAssignmentPage")


@_attrs_define
class GoalAssignmentPage:
    """
    Attributes:
        activities (list[GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal]):
        page (int):
        turns (list[GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal]):
    """

    activities: list[GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal]
    page: int
    turns: list[GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activities = []
        for activities_item_data in self.activities:
            activities_item = activities_item_data.to_dict()
            activities.append(activities_item)

        page = self.page

        turns = []
        for turns_item_data in self.turns:
            turns_item = turns_item_data.to_dict()
            turns.append(turns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activities": activities,
                "page": page,
                "turns": turns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_assigned_activity_is_one_activity_segment_that_belongs_to_the_goal import (
            GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal,
        )
        from ..models.goal_assigned_turn_is_one_message_of_the_conversation_that_belongs_to_the_goal import (
            GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal,
        )

        d = dict(src_dict)
        activities = []
        _activities = d.pop("activities")
        for activities_item_data in _activities:
            activities_item = GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal.from_dict(
                activities_item_data
            )

            activities.append(activities_item)

        page = d.pop("page")

        turns = []
        _turns = d.pop("turns")
        for turns_item_data in _turns:
            turns_item = GoalAssignedTurnIsOneMessageOfTheConversationThatBelongsToTheGoal.from_dict(turns_item_data)

            turns.append(turns_item)

        goal_assignment_page = cls(
            activities=activities,
            page=page,
            turns=turns,
        )

        goal_assignment_page.additional_properties = d
        return goal_assignment_page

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
