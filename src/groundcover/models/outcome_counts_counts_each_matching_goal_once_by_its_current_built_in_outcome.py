from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OutcomeCountsCountsEachMatchingGoalOnceByItsCurrentBuiltInOutcome")


@_attrs_define
class OutcomeCountsCountsEachMatchingGoalOnceByItsCurrentBuiltInOutcome:
    """Unknown includes goals without a current Outcome result.

    Attributes:
        abandoned (int):
        blocked (int):
        failure (int):
        partial_success (int):
        pending (int):
        success (int):
        unknown (int):
    """

    abandoned: int
    blocked: int
    failure: int
    partial_success: int
    pending: int
    success: int
    unknown: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        abandoned = self.abandoned

        blocked = self.blocked

        failure = self.failure

        partial_success = self.partial_success

        pending = self.pending

        success = self.success

        unknown = self.unknown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "abandoned": abandoned,
                "blocked": blocked,
                "failure": failure,
                "partial_success": partial_success,
                "pending": pending,
                "success": success,
                "unknown": unknown,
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
        abandoned = d.pop("abandoned")

        blocked = d.pop("blocked")

        failure = d.pop("failure")

        partial_success = d.pop("partial_success")

        pending = d.pop("pending")

        success = d.pop("success")

        unknown = d.pop("unknown")

        outcome_counts_counts_each_matching_goal_once_by_its_current_built_in_outcome = cls(
            abandoned=abandoned,
            blocked=blocked,
            failure=failure,
            partial_success=partial_success,
            pending=pending,
            success=success,
            unknown=unknown,
        )

        outcome_counts_counts_each_matching_goal_once_by_its_current_built_in_outcome.additional_properties = d
        return outcome_counts_counts_each_matching_goal_once_by_its_current_built_in_outcome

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
