from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_transcript_response_is_a_chaptered_timecoded_text_transcript_of_arum_session_idle_source import (
    SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource,
)
from ..models.session_transcript_response_is_a_chaptered_timecoded_text_transcript_of_arum_session_platform import (
    SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform,
)
from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.session_transcript_coverage_says_which_part_of_the_session_the_transcript_shows_in_full import (
        SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull,
    )
    from ..models.session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers import (
        SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers,
    )
    from ..models.session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start import (
        SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart,
    )


T = TypeVar("T", bound="SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSession")


@_attrs_define
class SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSession:
    """
    Attributes:
        coverage (SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull | Unset):
        has_activity (bool | Unset):
        has_product_evidence (bool | Unset):
        idle_source (SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource | Unset):
            IdleSource says which rule produced the transcript's "no activity" lines.
            velocity IdleSourceVelocity
            breadcrumbs IdleSourceBreadcrumbs
        line_count (int | Unset):
        platform (SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform | Unset):
        replay (SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers | Unset):
        replay_links (bool | Unset): ReplayLinks is true when the transcript's timestamps are gc-replay links, written
            as [<stamp>](gc-replay:<UTC ISO-8601 time with milliseconds>).
        session_end (datetime.datetime | Unset):
        session_id (str | Unset):
        session_start (datetime.datetime | Unset):
        transcript (str | Unset):
        truncated (bool | Unset):
        window (SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart |
            Unset):
    """

    coverage: SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull | Unset = UNSET
    has_activity: bool | Unset = UNSET
    has_product_evidence: bool | Unset = UNSET
    idle_source: SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource | Unset = UNSET
    line_count: int | Unset = UNSET
    platform: SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform | Unset = UNSET
    replay: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers | Unset = UNSET
    replay_links: bool | Unset = UNSET
    session_end: datetime.datetime | Unset = UNSET
    session_id: str | Unset = UNSET
    session_start: datetime.datetime | Unset = UNSET
    transcript: str | Unset = UNSET
    truncated: bool | Unset = UNSET
    window: (
        SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coverage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coverage, Unset):
            coverage = self.coverage.to_dict()

        has_activity = self.has_activity

        has_product_evidence = self.has_product_evidence

        idle_source: str | Unset = UNSET
        if not isinstance(self.idle_source, Unset):
            idle_source = self.idle_source.value

        line_count = self.line_count

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        replay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.replay, Unset):
            replay = self.replay.to_dict()

        replay_links = self.replay_links

        session_end: str | Unset = UNSET
        if not isinstance(self.session_end, Unset):
            session_end = self.session_end.isoformat()

        session_id = self.session_id

        session_start: str | Unset = UNSET
        if not isinstance(self.session_start, Unset):
            session_start = self.session_start.isoformat()

        transcript = self.transcript

        truncated = self.truncated

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if has_activity is not UNSET:
            field_dict["hasActivity"] = has_activity
        if has_product_evidence is not UNSET:
            field_dict["hasProductEvidence"] = has_product_evidence
        if idle_source is not UNSET:
            field_dict["idleSource"] = idle_source
        if line_count is not UNSET:
            field_dict["lineCount"] = line_count
        if platform is not UNSET:
            field_dict["platform"] = platform
        if replay is not UNSET:
            field_dict["replay"] = replay
        if replay_links is not UNSET:
            field_dict["replayLinks"] = replay_links
        if session_end is not UNSET:
            field_dict["sessionEnd"] = session_end
        if session_id is not UNSET:
            field_dict["sessionID"] = session_id
        if session_start is not UNSET:
            field_dict["sessionStart"] = session_start
        if transcript is not UNSET:
            field_dict["transcript"] = transcript
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if window is not UNSET:
            field_dict["window"] = window

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_transcript_coverage_says_which_part_of_the_session_the_transcript_shows_in_full import (
            SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull,
        )
        from ..models.session_transcript_replay_reports_how_much_of_the_session_replay_the_transcript_covers import (
            SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers,
        )
        from ..models.session_transcript_window_is_the_part_of_the_session_the_transcript_covers_in_milliseconds_after_the_session_start import (
            SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart,
        )

        d = dict(src_dict)
        _coverage = d.pop("coverage", UNSET)
        coverage: SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull | Unset
        if isinstance(_coverage, Unset) or _coverage is None:
            coverage = UNSET
        else:
            coverage = SessionTranscriptCoverageSaysWhichPartOfTheSessionTheTranscriptShowsInFull.from_dict(_coverage)

        has_activity = d.pop("hasActivity", UNSET)

        has_product_evidence = d.pop("hasProductEvidence", UNSET)

        _idle_source = d.pop("idleSource", UNSET)
        idle_source: SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource | Unset
        if isinstance(_idle_source, Unset) or _idle_source is None:
            idle_source = UNSET
        else:
            idle_source = SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionIdleSource(
                _idle_source
            )

        line_count = d.pop("lineCount", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform | Unset
        if isinstance(_platform, Unset) or _platform is None:
            platform = UNSET
        else:
            platform = SessionTranscriptResponseIsAChapteredTimecodedTextTranscriptOfARUMSessionPlatform(_platform)

        _replay = d.pop("replay", UNSET)
        replay: SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers | Unset
        if isinstance(_replay, Unset) or _replay is None:
            replay = UNSET
        else:
            replay = SessionTranscriptReplayReportsHowMuchOfTheSessionReplayTheTranscriptCovers.from_dict(_replay)

        replay_links = d.pop("replayLinks", UNSET)

        _session_end = d.pop("sessionEnd", UNSET)
        session_end: datetime.datetime | Unset
        if isinstance(_session_end, Unset) or _session_end is None:
            session_end = UNSET
        else:
            session_end = parse_datetime(_session_end)

        session_id = d.pop("sessionID", UNSET)

        _session_start = d.pop("sessionStart", UNSET)
        session_start: datetime.datetime | Unset
        if isinstance(_session_start, Unset) or _session_start is None:
            session_start = UNSET
        else:
            session_start = parse_datetime(_session_start)

        transcript = d.pop("transcript", UNSET)

        truncated = d.pop("truncated", UNSET)

        _window = d.pop("window", UNSET)
        window: (
            SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart | Unset
        )
        if isinstance(_window, Unset) or _window is None:
            window = UNSET
        else:
            window = SessionTranscriptWindowIsThePartOfTheSessionTheTranscriptCoversInMillisecondsAfterTheSessionStart.from_dict(
                _window
            )

        session_transcript_response_is_a_chaptered_timecoded_text_transcript_of_arum_session = cls(
            coverage=coverage,
            has_activity=has_activity,
            has_product_evidence=has_product_evidence,
            idle_source=idle_source,
            line_count=line_count,
            platform=platform,
            replay=replay,
            replay_links=replay_links,
            session_end=session_end,
            session_id=session_id,
            session_start=session_start,
            transcript=transcript,
            truncated=truncated,
            window=window,
        )

        session_transcript_response_is_a_chaptered_timecoded_text_transcript_of_arum_session.additional_properties = d
        return session_transcript_response_is_a_chaptered_timecoded_text_transcript_of_arum_session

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
