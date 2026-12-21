from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item import (
        GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem,
    )


T = TypeVar("T", bound="GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal")


@_attrs_define
class GoalAssignedActivityIsOneActivitySegmentThatBelongsToTheGoal:
    """
    Attributes:
        segment_id (str):
        source_refs (list[GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem]):
        invocation_id (str | Unset): Segments split from one invocation keep that invocation's ID.
    """

    segment_id: str
    source_refs: list[GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem]
    invocation_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        source_refs = []
        for source_refs_item_data in self.source_refs:
            source_refs_item = source_refs_item_data.to_dict()
            source_refs.append(source_refs_item)

        invocation_id = self.invocation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "segmentId": segment_id,
                "sourceRefs": source_refs,
            }
        )
        if invocation_id is not UNSET:
            field_dict["invocationId"] = invocation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item import (
            GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem,
        )

        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        source_refs = []
        _source_refs = d.pop("sourceRefs")
        for source_refs_item_data in _source_refs:
            source_refs_item = GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem.from_dict(
                source_refs_item_data
            )

            source_refs.append(source_refs_item)

        invocation_id = d.pop("invocationId", UNSET)

        goal_assigned_activity_is_one_activity_segment_that_belongs_to_the_goal = cls(
            segment_id=segment_id,
            source_refs=source_refs,
            invocation_id=invocation_id,
        )

        goal_assigned_activity_is_one_activity_segment_that_belongs_to_the_goal.additional_properties = d
        return goal_assigned_activity_is_one_activity_segment_that_belongs_to_the_goal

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
