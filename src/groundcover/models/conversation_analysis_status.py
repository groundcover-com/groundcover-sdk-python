from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_analysis_status_phase import ConversationAnalysisStatusPhase
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ConversationAnalysisStatus")


@_attrs_define
class ConversationAnalysisStatus:
    """
    Attributes:
        phase (ConversationAnalysisStatusPhase):
        retry_at (datetime.datetime | Unset):
    """

    phase: ConversationAnalysisStatusPhase
    retry_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        phase = self.phase.value

        retry_at: str | Unset = UNSET
        if not isinstance(self.retry_at, Unset):
            retry_at = self.retry_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "phase": phase,
            }
        )
        if retry_at is not UNSET:
            field_dict["retry_at"] = retry_at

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
        phase = ConversationAnalysisStatusPhase(d.pop("phase"))

        _retry_at = d.pop("retry_at", UNSET)
        retry_at: datetime.datetime | Unset
        if isinstance(_retry_at, Unset) or _retry_at is None:
            retry_at = UNSET
        else:
            retry_at = parse_datetime(_retry_at)

        conversation_analysis_status = cls(
            phase=phase,
            retry_at=retry_at,
        )

        conversation_analysis_status.additional_properties = d
        return conversation_analysis_status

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
