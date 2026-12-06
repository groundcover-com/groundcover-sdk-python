from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_transcript_error_details_is_the_details_object_of_a400_with_code_invalidargument_field import (
    SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField,
)
from ..models.session_transcript_error_details_is_the_details_object_of_a400_with_code_invalidargument_rule import (
    SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENT")


@_attrs_define
class SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENT:
    """
    Attributes:
        field (SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField | Unset): Field is the
            request field that broke the rule.
            Absent when the rule concerns the session found by the lookup, not a field the request sent.
            sessionID TranscriptFieldSessionID
            start TranscriptFieldStart
            end TranscriptFieldEnd
            platform TranscriptFieldPlatform
            sessionStart TranscriptFieldSessionStart
            sessionEnd TranscriptFieldSessionEnd
            windowFromMs TranscriptFieldWindowFromMs
            windowToMs TranscriptFieldWindowToMs
        rule (SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule | Unset):
    """

    field: SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField | Unset = UNSET
    rule: SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field: str | Unset = UNSET
        if not isinstance(self.field, Unset):
            field = self.field.value

        rule: str | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if rule is not UNSET:
            field_dict["rule"] = rule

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
        _field = d.pop("field", UNSET)
        field: SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField | Unset
        if isinstance(_field, Unset) or _field is None:
            field = UNSET
        else:
            field = SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTField(_field)

        _rule = d.pop("rule", UNSET)
        rule: SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule | Unset
        if isinstance(_rule, Unset) or _rule is None:
            rule = UNSET
        else:
            rule = SessionTranscriptErrorDetailsIsTheDetailsObjectOfA400WithCodeINVALIDARGUMENTRule(_rule)

        session_transcript_error_details_is_the_details_object_of_a400_with_code_invalidargument = cls(
            field=field,
            rule=rule,
        )

        session_transcript_error_details_is_the_details_object_of_a400_with_code_invalidargument.additional_properties = d
        return session_transcript_error_details_is_the_details_object_of_a400_with_code_invalidargument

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
