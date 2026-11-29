from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FirstSpanRequestNamesOneGoalVersionFromTheGoalList")


@_attrs_define
class FirstSpanRequestNamesOneGoalVersionFromTheGoalList:
    """
    Attributes:
        conversation_key (str):
        goal_id (str):
        goal_version (str): GoalVersion is the row's goalVersion, a decimal version.
    """

    conversation_key: str
    goal_id: str
    goal_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversation_key = self.conversation_key

        goal_id = self.goal_id

        goal_version = self.goal_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conversationKey": conversation_key,
                "goalId": goal_id,
                "goalVersion": goal_version,
            }
        )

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
        conversation_key = d.pop("conversationKey")

        goal_id = d.pop("goalId")

        goal_version = d.pop("goalVersion")

        first_span_request_names_one_goal_version_from_the_goal_list = cls(
            conversation_key=conversation_key,
            goal_id=goal_id,
            goal_version=goal_version,
        )

        first_span_request_names_one_goal_version_from_the_goal_list.additional_properties = d
        return first_span_request_names_one_goal_version_from_the_goal_list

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
