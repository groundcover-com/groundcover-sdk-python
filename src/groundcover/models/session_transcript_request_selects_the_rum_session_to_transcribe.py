from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_transcript_request_selects_the_rum_session_to_transcribe_platform import (
    SessionTranscriptRequestSelectsTheRUMSessionToTranscribePlatform,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="SessionTranscriptRequestSelectsTheRUMSessionToTranscribe")


@_attrs_define
class SessionTranscriptRequestSelectsTheRUMSessionToTranscribe:
    """
    Attributes:
        end (datetime.datetime): End time of the request range
        session_id (str): SessionID is the RUM session identifier.
        start (datetime.datetime): Start time of the request range
        has_replay (bool | Unset): HasReplay says whether the session recorded a replay. Empty resolves it.
        platform (SessionTranscriptRequestSelectsTheRUMSessionToTranscribePlatform | Unset): Platform of the session.
            Empty resolves it from the session's data.
        replay_links (bool | Unset): ReplayLinks renders each transcript timestamp as a gc-replay link, [<stamp>](gc-
            replay:<UTC ISO-8601 time with milliseconds>). The response's replayLinks says whether they were written.
        session_end (datetime.datetime | Unset): SessionEnd is the session's last event time. With SessionStart and
            Platform it skips the session lookup.
        session_start (datetime.datetime | Unset): SessionStart is the session's first event time. With SessionEnd and
            Platform it skips the session lookup.
        window_from_ms (int | Unset): WindowFromMs limits the transcript to the part of the session that starts this
            many milliseconds after the session start.
        window_to_ms (int | Unset): WindowToMs limits the transcript to the part of the session that ends this many
            milliseconds after the session start.
    """

    end: datetime.datetime
    session_id: str
    start: datetime.datetime
    has_replay: bool | Unset = UNSET
    platform: SessionTranscriptRequestSelectsTheRUMSessionToTranscribePlatform | Unset = UNSET
    replay_links: bool | Unset = UNSET
    session_end: datetime.datetime | Unset = UNSET
    session_start: datetime.datetime | Unset = UNSET
    window_from_ms: int | Unset = UNSET
    window_to_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end.isoformat()

        session_id = self.session_id

        start = self.start.isoformat()

        has_replay = self.has_replay

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        replay_links = self.replay_links

        session_end: str | Unset = UNSET
        if not isinstance(self.session_end, Unset):
            session_end = self.session_end.isoformat()

        session_start: str | Unset = UNSET
        if not isinstance(self.session_start, Unset):
            session_start = self.session_start.isoformat()

        window_from_ms = self.window_from_ms

        window_to_ms = self.window_to_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end": end,
                "sessionID": session_id,
                "start": start,
            }
        )
        if has_replay is not UNSET:
            field_dict["hasReplay"] = has_replay
        if platform is not UNSET:
            field_dict["platform"] = platform
        if replay_links is not UNSET:
            field_dict["replayLinks"] = replay_links
        if session_end is not UNSET:
            field_dict["sessionEnd"] = session_end
        if session_start is not UNSET:
            field_dict["sessionStart"] = session_start
        if window_from_ms is not UNSET:
            field_dict["windowFromMs"] = window_from_ms
        if window_to_ms is not UNSET:
            field_dict["windowToMs"] = window_to_ms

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
        end = parse_datetime(d.pop("end"))

        session_id = d.pop("sessionID")

        start = parse_datetime(d.pop("start"))

        has_replay = d.pop("hasReplay", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: SessionTranscriptRequestSelectsTheRUMSessionToTranscribePlatform | Unset
        if isinstance(_platform, Unset) or _platform is None:
            platform = UNSET
        else:
            platform = SessionTranscriptRequestSelectsTheRUMSessionToTranscribePlatform(_platform)

        replay_links = d.pop("replayLinks", UNSET)

        _session_end = d.pop("sessionEnd", UNSET)
        session_end: datetime.datetime | Unset
        if isinstance(_session_end, Unset) or _session_end is None:
            session_end = UNSET
        else:
            session_end = parse_datetime(_session_end)

        _session_start = d.pop("sessionStart", UNSET)
        session_start: datetime.datetime | Unset
        if isinstance(_session_start, Unset) or _session_start is None:
            session_start = UNSET
        else:
            session_start = parse_datetime(_session_start)

        window_from_ms = d.pop("windowFromMs", UNSET)

        window_to_ms = d.pop("windowToMs", UNSET)

        session_transcript_request_selects_the_rum_session_to_transcribe = cls(
            end=end,
            session_id=session_id,
            start=start,
            has_replay=has_replay,
            platform=platform,
            replay_links=replay_links,
            session_end=session_end,
            session_start=session_start,
            window_from_ms=window_from_ms,
            window_to_ms=window_to_ms,
        )

        session_transcript_request_selects_the_rum_session_to_transcribe.additional_properties = d
        return session_transcript_request_selects_the_rum_session_to_transcribe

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
