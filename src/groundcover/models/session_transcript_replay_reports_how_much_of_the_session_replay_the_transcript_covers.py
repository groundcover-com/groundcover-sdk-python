from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers_reason import (
    SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason,
)
from ..models.session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers_status import (
    SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers")


@_attrs_define
class SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers:
    """
    Attributes:
        complete_until_ms (int | Unset): CompleteUntilMs is the offset from sessionStart the replay was read to, when
            the read was cut short.
        reason (SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason | Unset): Reason is set
            when Status is unavailable.
            no_recording ReplayReasonNoRecording
            expired ReplayReasonExpired
            web_only ReplayReasonWebOnly
        reason_text (str | Unset): ReasonText is Reason as a sentence for people; its wording may change.
        status (SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus | Unset):
    """

    complete_until_ms: int | Unset = UNSET
    reason: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason | Unset = UNSET
    reason_text: str | Unset = UNSET
    status: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        complete_until_ms = self.complete_until_ms

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        reason_text = self.reason_text

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if complete_until_ms is not UNSET:
            field_dict["completeUntilMs"] = complete_until_ms
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_text is not UNSET:
            field_dict["reasonText"] = reason_text
        if status is not UNSET:
            field_dict["status"] = status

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
        complete_until_ms = d.pop("completeUntilMs", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason | Unset
        if isinstance(_reason, Unset) or _reason is None:
            reason = UNSET
        else:
            reason = SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversReason(_reason)

        reason_text = d.pop("reasonText", UNSET)

        _status = d.pop("status", UNSET)
        status: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus | Unset
        if isinstance(_status, Unset) or _status is None:
            status = UNSET
        else:
            status = SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCoversStatus(_status)

        session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers = cls(
            complete_until_ms=complete_until_ms,
            reason=reason,
            reason_text=reason_text,
            status=status,
        )

        session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers.additional_properties = d
        return session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers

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
