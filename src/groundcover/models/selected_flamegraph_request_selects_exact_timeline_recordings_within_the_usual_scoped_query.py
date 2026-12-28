from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery")


@_attrs_define
class SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery:
    """
    Attributes:
        capture_ids (list[str]): Exact IDs returned by the profile timeline. Empty selects no recordings.
        end (datetime.datetime): End time of the request range
        query (str): GCQL filter expression pinning workload, profile_type, and sample_type.
            in: query
        start (datetime.datetime): Start time of the request range
        focus (str | Unset): JSON array of exact root-to-leaf frame names. The selected frame becomes
            the first level beneath root. Omit or pass [] for the full tree.
            in: query
        frame_filter (str | Unset): Case-sensitive substring matched against any frame in a stack.
            in: query
        invert (bool | Unset): Return leaves first, after applying focus and frameFilter. Sampled-function
            totals use all matching stacks, before the caller-detail limit.
            in: query
        limit (int | Unset): Maximum detailed stacks, at most 50000. Omitted on /flamegraph without
            focus, frameFilter or invert, the tree folds every matching stack;
            otherwise it defaults to 50000. Inverted function totals include all
            matching stacks.
            in: query
    """

    capture_ids: list[str]
    end: datetime.datetime
    query: str
    start: datetime.datetime
    focus: str | Unset = UNSET
    frame_filter: str | Unset = UNSET
    invert: bool | Unset = UNSET
    limit: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capture_ids = self.capture_ids

        end = self.end.isoformat()

        query = self.query

        start = self.start.isoformat()

        focus = self.focus

        frame_filter = self.frame_filter

        invert = self.invert

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "captureIds": capture_ids,
                "end": end,
                "query": query,
                "start": start,
            }
        )
        if focus is not UNSET:
            field_dict["focus"] = focus
        if frame_filter is not UNSET:
            field_dict["frameFilter"] = frame_filter
        if invert is not UNSET:
            field_dict["invert"] = invert
        if limit is not UNSET:
            field_dict["limit"] = limit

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
        capture_ids = cast(list[str], d.pop("captureIds"))

        end = parse_datetime(d.pop("end"))

        query = d.pop("query")

        start = parse_datetime(d.pop("start"))

        focus = d.pop("focus", UNSET)

        frame_filter = d.pop("frameFilter", UNSET)

        invert = d.pop("invert", UNSET)

        limit = d.pop("limit", UNSET)

        selected_flamegraph_request_selects_exact_timeline_recordings_within_the_usual_scoped_query = cls(
            capture_ids=capture_ids,
            end=end,
            query=query,
            start=start,
            focus=focus,
            frame_filter=frame_filter,
            invert=invert,
            limit=limit,
        )

        selected_flamegraph_request_selects_exact_timeline_recordings_within_the_usual_scoped_query.additional_properties = d
        return selected_flamegraph_request_selects_exact_timeline_recordings_within_the_usual_scoped_query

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
