from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem")


@_attrs_define
class GoalSourceRefIsOneRecordedPositionThatSupportsAnAssignedItem:
    """
    Attributes:
        content_hash (str):
        guid (str): The GUID of the recorded copy of the span: a 64-bit number, as text.
        recorded_timestamp (datetime.datetime): The span's start time.
        span_id (str):
        trace_id (str):
        from_ (datetime.datetime | Unset): From and To bound a part of the span as [from, to). Absent when the
            reference covers the whole span.
        message_index (int | Unset): The message's index in the recorded attribute.
        part_index (int | Unset): The part's index in the recorded message.
        source_attribute (str | Unset): The span attribute that holds the message: gen_ai.input.messages,
            gen_ai.output.messages or gen_ai.system_instructions.
        to (datetime.datetime | Unset):
    """

    content_hash: str
    guid: str
    recorded_timestamp: datetime.datetime
    span_id: str
    trace_id: str
    from_: datetime.datetime | Unset = UNSET
    message_index: int | Unset = UNSET
    part_index: int | Unset = UNSET
    source_attribute: str | Unset = UNSET
    to: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_hash = self.content_hash

        guid = self.guid

        recorded_timestamp = self.recorded_timestamp.isoformat()

        span_id = self.span_id

        trace_id = self.trace_id

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        message_index = self.message_index

        part_index = self.part_index

        source_attribute = self.source_attribute

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contentHash": content_hash,
                "guid": guid,
                "recordedTimestamp": recorded_timestamp,
                "spanId": span_id,
                "traceId": trace_id,
            }
        )
        if from_ is not UNSET:
            field_dict["from"] = from_
        if message_index is not UNSET:
            field_dict["messageIndex"] = message_index
        if part_index is not UNSET:
            field_dict["partIndex"] = part_index
        if source_attribute is not UNSET:
            field_dict["sourceAttribute"] = source_attribute
        if to is not UNSET:
            field_dict["to"] = to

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
        content_hash = d.pop("contentHash")

        guid = d.pop("guid")

        recorded_timestamp = parse_datetime(d.pop("recordedTimestamp"))

        span_id = d.pop("spanId")

        trace_id = d.pop("traceId")

        _from_ = d.pop("from", UNSET)
        from_: datetime.datetime | Unset
        if isinstance(_from_, Unset) or _from_ is None:
            from_ = UNSET
        else:
            from_ = parse_datetime(_from_)

        message_index = d.pop("messageIndex", UNSET)

        part_index = d.pop("partIndex", UNSET)

        source_attribute = d.pop("sourceAttribute", UNSET)

        _to = d.pop("to", UNSET)
        to: datetime.datetime | Unset
        if isinstance(_to, Unset) or _to is None:
            to = UNSET
        else:
            to = parse_datetime(_to)

        goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item = cls(
            content_hash=content_hash,
            guid=guid,
            recorded_timestamp=recorded_timestamp,
            span_id=span_id,
            trace_id=trace_id,
            from_=from_,
            message_index=message_index,
            part_index=part_index,
            source_attribute=source_attribute,
            to=to,
        )

        goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item.additional_properties = d
        return goal_source_ref_is_one_recorded_position_that_supports_an_assigned_item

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
