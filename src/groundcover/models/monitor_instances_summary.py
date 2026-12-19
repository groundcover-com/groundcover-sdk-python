from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="MonitorInstancesSummary")


@_attrs_define
class MonitorInstancesSummary:
    """
    Attributes:
        alerting_count (int | Unset):
        avg_evaluation_duration_seconds (float | Unset):
        first_firing_start (datetime.datetime | Unset):
        fully_silenced (bool | Unset):
        last_evaluation_error (str | Unset):
        last_evaluation_error_timestamp (datetime.datetime | Unset):
        last_evaluation_timestamp (datetime.datetime | Unset):
        last_firing_start (datetime.datetime | Unset):
        last_resolved (datetime.datetime | Unset):
        last_state_start (datetime.datetime | Unset):
        max_evaluation_duration_seconds (float | Unset):
        min_evaluation_duration_seconds (float | Unset):
        monitor_id (str | Unset):
        silenced (bool | Unset):
        state (str | Unset):
    """

    alerting_count: int | Unset = UNSET
    avg_evaluation_duration_seconds: float | Unset = UNSET
    first_firing_start: datetime.datetime | Unset = UNSET
    fully_silenced: bool | Unset = UNSET
    last_evaluation_error: str | Unset = UNSET
    last_evaluation_error_timestamp: datetime.datetime | Unset = UNSET
    last_evaluation_timestamp: datetime.datetime | Unset = UNSET
    last_firing_start: datetime.datetime | Unset = UNSET
    last_resolved: datetime.datetime | Unset = UNSET
    last_state_start: datetime.datetime | Unset = UNSET
    max_evaluation_duration_seconds: float | Unset = UNSET
    min_evaluation_duration_seconds: float | Unset = UNSET
    monitor_id: str | Unset = UNSET
    silenced: bool | Unset = UNSET
    state: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alerting_count = self.alerting_count

        avg_evaluation_duration_seconds = self.avg_evaluation_duration_seconds

        first_firing_start: str | Unset = UNSET
        if not isinstance(self.first_firing_start, Unset):
            first_firing_start = self.first_firing_start.isoformat()

        fully_silenced = self.fully_silenced

        last_evaluation_error = self.last_evaluation_error

        last_evaluation_error_timestamp: str | Unset = UNSET
        if not isinstance(self.last_evaluation_error_timestamp, Unset):
            last_evaluation_error_timestamp = self.last_evaluation_error_timestamp.isoformat()

        last_evaluation_timestamp: str | Unset = UNSET
        if not isinstance(self.last_evaluation_timestamp, Unset):
            last_evaluation_timestamp = self.last_evaluation_timestamp.isoformat()

        last_firing_start: str | Unset = UNSET
        if not isinstance(self.last_firing_start, Unset):
            last_firing_start = self.last_firing_start.isoformat()

        last_resolved: str | Unset = UNSET
        if not isinstance(self.last_resolved, Unset):
            last_resolved = self.last_resolved.isoformat()

        last_state_start: str | Unset = UNSET
        if not isinstance(self.last_state_start, Unset):
            last_state_start = self.last_state_start.isoformat()

        max_evaluation_duration_seconds = self.max_evaluation_duration_seconds

        min_evaluation_duration_seconds = self.min_evaluation_duration_seconds

        monitor_id = self.monitor_id

        silenced = self.silenced

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alerting_count is not UNSET:
            field_dict["alertingCount"] = alerting_count
        if avg_evaluation_duration_seconds is not UNSET:
            field_dict["avgEvaluationDurationSeconds"] = avg_evaluation_duration_seconds
        if first_firing_start is not UNSET:
            field_dict["firstFiringStart"] = first_firing_start
        if fully_silenced is not UNSET:
            field_dict["fullySilenced"] = fully_silenced
        if last_evaluation_error is not UNSET:
            field_dict["lastEvaluationError"] = last_evaluation_error
        if last_evaluation_error_timestamp is not UNSET:
            field_dict["lastEvaluationErrorTimestamp"] = last_evaluation_error_timestamp
        if last_evaluation_timestamp is not UNSET:
            field_dict["lastEvaluationTimestamp"] = last_evaluation_timestamp
        if last_firing_start is not UNSET:
            field_dict["lastFiringStart"] = last_firing_start
        if last_resolved is not UNSET:
            field_dict["lastResolved"] = last_resolved
        if last_state_start is not UNSET:
            field_dict["lastStateStart"] = last_state_start
        if max_evaluation_duration_seconds is not UNSET:
            field_dict["maxEvaluationDurationSeconds"] = max_evaluation_duration_seconds
        if min_evaluation_duration_seconds is not UNSET:
            field_dict["minEvaluationDurationSeconds"] = min_evaluation_duration_seconds
        if monitor_id is not UNSET:
            field_dict["monitorId"] = monitor_id
        if silenced is not UNSET:
            field_dict["silenced"] = silenced
        if state is not UNSET:
            field_dict["state"] = state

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
        alerting_count = d.pop("alertingCount", UNSET)

        avg_evaluation_duration_seconds = d.pop("avgEvaluationDurationSeconds", UNSET)

        _first_firing_start = d.pop("firstFiringStart", UNSET)
        first_firing_start: datetime.datetime | Unset
        if isinstance(_first_firing_start, Unset) or _first_firing_start is None:
            first_firing_start = UNSET
        else:
            first_firing_start = parse_datetime(_first_firing_start)

        fully_silenced = d.pop("fullySilenced", UNSET)

        last_evaluation_error = d.pop("lastEvaluationError", UNSET)

        _last_evaluation_error_timestamp = d.pop("lastEvaluationErrorTimestamp", UNSET)
        last_evaluation_error_timestamp: datetime.datetime | Unset
        if isinstance(_last_evaluation_error_timestamp, Unset) or _last_evaluation_error_timestamp is None:
            last_evaluation_error_timestamp = UNSET
        else:
            last_evaluation_error_timestamp = parse_datetime(_last_evaluation_error_timestamp)

        _last_evaluation_timestamp = d.pop("lastEvaluationTimestamp", UNSET)
        last_evaluation_timestamp: datetime.datetime | Unset
        if isinstance(_last_evaluation_timestamp, Unset) or _last_evaluation_timestamp is None:
            last_evaluation_timestamp = UNSET
        else:
            last_evaluation_timestamp = parse_datetime(_last_evaluation_timestamp)

        _last_firing_start = d.pop("lastFiringStart", UNSET)
        last_firing_start: datetime.datetime | Unset
        if isinstance(_last_firing_start, Unset) or _last_firing_start is None:
            last_firing_start = UNSET
        else:
            last_firing_start = parse_datetime(_last_firing_start)

        _last_resolved = d.pop("lastResolved", UNSET)
        last_resolved: datetime.datetime | Unset
        if isinstance(_last_resolved, Unset) or _last_resolved is None:
            last_resolved = UNSET
        else:
            last_resolved = parse_datetime(_last_resolved)

        _last_state_start = d.pop("lastStateStart", UNSET)
        last_state_start: datetime.datetime | Unset
        if isinstance(_last_state_start, Unset) or _last_state_start is None:
            last_state_start = UNSET
        else:
            last_state_start = parse_datetime(_last_state_start)

        max_evaluation_duration_seconds = d.pop("maxEvaluationDurationSeconds", UNSET)

        min_evaluation_duration_seconds = d.pop("minEvaluationDurationSeconds", UNSET)

        monitor_id = d.pop("monitorId", UNSET)

        silenced = d.pop("silenced", UNSET)

        state = d.pop("state", UNSET)

        monitor_instances_summary = cls(
            alerting_count=alerting_count,
            avg_evaluation_duration_seconds=avg_evaluation_duration_seconds,
            first_firing_start=first_firing_start,
            fully_silenced=fully_silenced,
            last_evaluation_error=last_evaluation_error,
            last_evaluation_error_timestamp=last_evaluation_error_timestamp,
            last_evaluation_timestamp=last_evaluation_timestamp,
            last_firing_start=last_firing_start,
            last_resolved=last_resolved,
            last_state_start=last_state_start,
            max_evaluation_duration_seconds=max_evaluation_duration_seconds,
            min_evaluation_duration_seconds=min_evaluation_duration_seconds,
            monitor_id=monitor_id,
            silenced=silenced,
            state=state,
        )

        monitor_instances_summary.additional_properties = d
        return monitor_instances_summary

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
