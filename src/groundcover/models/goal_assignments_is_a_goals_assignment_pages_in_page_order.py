from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.goal_assignment_page import GoalAssignmentPage


T = TypeVar("T", bound="GoalAssignmentsIsAGoalsAssignmentPagesInPageOrder")


@_attrs_define
class GoalAssignmentsIsAGoalsAssignmentPagesInPageOrder:
    """
    Attributes:
        pages (list[GoalAssignmentPage]):
    """

    pages: list[GoalAssignmentPage]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pages": pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_assignment_page import GoalAssignmentPage

        d = dict(src_dict)
        pages = []
        _pages = d.pop("pages")
        for pages_item_data in _pages:
            pages_item = GoalAssignmentPage.from_dict(pages_item_data)

            pages.append(pages_item)

        goal_assignments_is_a_goals_assignment_pages_in_page_order = cls(
            pages=pages,
        )

        goal_assignments_is_a_goals_assignment_pages_in_page_order.additional_properties = d
        return goal_assignments_is_a_goals_assignment_pages_in_page_order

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
