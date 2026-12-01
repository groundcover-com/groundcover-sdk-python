from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="GoalSpanIsTheFirstSpanTheGoalWasFoundIn")


@_attrs_define
class GoalSpanIsTheFirstSpanTheGoalWasFoundIn:
    """
    Attributes:
        span_id (str):
        span_timestamp (datetime.datetime):
        trace_id (str):
        conversation_id (str | Unset): The verified conversation ID, when available.
    """

    span_id: str
    span_timestamp: datetime.datetime
    trace_id: str
    conversation_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        span_id = self.span_id

        span_timestamp = self.span_timestamp.isoformat()

        trace_id = self.trace_id

        conversation_id = self.conversation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "spanId": span_id,
                "spanTimestamp": span_timestamp,
                "traceId": trace_id,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id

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
        span_id = d.pop("spanId")

        span_timestamp = parse_datetime(d.pop("spanTimestamp"))

        trace_id = d.pop("traceId")

        conversation_id = d.pop("conversationId", UNSET)

        goal_span_is_the_first_span_the_goal_was_found_in = cls(
            span_id=span_id,
            span_timestamp=span_timestamp,
            trace_id=trace_id,
            conversation_id=conversation_id,
        )

        goal_span_is_the_first_span_the_goal_was_found_in.additional_properties = d
        return goal_span_is_the_first_span_the_goal_was_found_in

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
