from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.formatted_evaluation_error import FormattedEvaluationError
    from ..models.monitor_trigger import MonitorTrigger
    from ..models.silence import Silence
    from ..models.string_map import StringMap


T = TypeVar("T", bound="MonitorSummaryItem")


@_attrs_define
class MonitorSummaryItem:
    """
    Attributes:
        alerting_count (int | Unset):
        avg_evaluation_duration_seconds (float | Unset):
        category (str | Unset):
        created_at (datetime.datetime | Unset):
        created_by (int | Unset):
        created_by_email (str | Unset):
        description (str | Unset):
        execution_error_state (str | Unset): Taken from https://github.com/grafana/grafana-api-golang-
            client/blob/master/alerting_alert_rule.go#L48-L58
        first_firing_start (datetime.datetime | Unset):
        fully_silenced (bool | Unset):
        header (str | Unset):
        interval (Any | Unset): MonitorInterval is embedded in other types, not directly exposed
        is_paused (bool | Unset):
        is_provisioned (bool | Unset):
        labels_mapping (StringMap | Unset):
        last_evaluation_error (str | Unset):
        last_evaluation_error_formatted (FormattedEvaluationError | Unset):
        last_evaluation_error_timestamp (datetime.datetime | Unset):
        last_evaluation_timestamp (datetime.datetime | Unset):
        last_firing_start (datetime.datetime | Unset):
        last_resolved (datetime.datetime | Unset):
        last_state_start (datetime.datetime | Unset):
        max_evaluation_duration_seconds (float | Unset):
        measurement_type (str | Unset):
        min_evaluation_duration_seconds (float | Unset):
        monitor_id (str | Unset):
        no_data_state (str | Unset):
        origin_id (str | Unset):
        origin_type (str | Unset):
        reducer (str | Unset):
        severity (str | Unset):
        silenced (bool | Unset):
        silences (list[Silence] | Unset):
        state (str | Unset):
        template (str | Unset):
        title (str | Unset):
        trigger (MonitorTrigger | Unset):
        updated_at (datetime.datetime | Unset):
        uuid (UUID | Unset):
    """

    alerting_count: int | Unset = UNSET
    avg_evaluation_duration_seconds: float | Unset = UNSET
    category: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    created_by: int | Unset = UNSET
    created_by_email: str | Unset = UNSET
    description: str | Unset = UNSET
    execution_error_state: str | Unset = UNSET
    first_firing_start: datetime.datetime | Unset = UNSET
    fully_silenced: bool | Unset = UNSET
    header: str | Unset = UNSET
    interval: Any | Unset = UNSET
    is_paused: bool | Unset = UNSET
    is_provisioned: bool | Unset = UNSET
    labels_mapping: StringMap | Unset = UNSET
    last_evaluation_error: str | Unset = UNSET
    last_evaluation_error_formatted: FormattedEvaluationError | Unset = UNSET
    last_evaluation_error_timestamp: datetime.datetime | Unset = UNSET
    last_evaluation_timestamp: datetime.datetime | Unset = UNSET
    last_firing_start: datetime.datetime | Unset = UNSET
    last_resolved: datetime.datetime | Unset = UNSET
    last_state_start: datetime.datetime | Unset = UNSET
    max_evaluation_duration_seconds: float | Unset = UNSET
    measurement_type: str | Unset = UNSET
    min_evaluation_duration_seconds: float | Unset = UNSET
    monitor_id: str | Unset = UNSET
    no_data_state: str | Unset = UNSET
    origin_id: str | Unset = UNSET
    origin_type: str | Unset = UNSET
    reducer: str | Unset = UNSET
    severity: str | Unset = UNSET
    silenced: bool | Unset = UNSET
    silences: list[Silence] | Unset = UNSET
    state: str | Unset = UNSET
    template: str | Unset = UNSET
    title: str | Unset = UNSET
    trigger: MonitorTrigger | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    uuid: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alerting_count = self.alerting_count

        avg_evaluation_duration_seconds = self.avg_evaluation_duration_seconds

        category = self.category

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by = self.created_by

        created_by_email = self.created_by_email

        description = self.description

        execution_error_state = self.execution_error_state

        first_firing_start: str | Unset = UNSET
        if not isinstance(self.first_firing_start, Unset):
            first_firing_start = self.first_firing_start.isoformat()

        fully_silenced = self.fully_silenced

        header = self.header

        interval = self.interval

        is_paused = self.is_paused

        is_provisioned = self.is_provisioned

        labels_mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels_mapping, Unset):
            labels_mapping = self.labels_mapping.to_dict()

        last_evaluation_error = self.last_evaluation_error

        last_evaluation_error_formatted: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_evaluation_error_formatted, Unset):
            last_evaluation_error_formatted = self.last_evaluation_error_formatted.to_dict()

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

        measurement_type = self.measurement_type

        min_evaluation_duration_seconds = self.min_evaluation_duration_seconds

        monitor_id = self.monitor_id

        no_data_state = self.no_data_state

        origin_id = self.origin_id

        origin_type = self.origin_type

        reducer = self.reducer

        severity = self.severity

        silenced = self.silenced

        silences: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.silences, Unset):
            silences = []
            for silences_item_data in self.silences:
                silences_item = silences_item_data.to_dict()
                silences.append(silences_item)

        state = self.state

        template = self.template

        title = self.title

        trigger: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        uuid: str | Unset = UNSET
        if not isinstance(self.uuid, Unset):
            uuid = str(self.uuid)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alerting_count is not UNSET:
            field_dict["alertingCount"] = alerting_count
        if avg_evaluation_duration_seconds is not UNSET:
            field_dict["avgEvaluationDurationSeconds"] = avg_evaluation_duration_seconds
        if category is not UNSET:
            field_dict["category"] = category
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_email is not UNSET:
            field_dict["createdByEmail"] = created_by_email
        if description is not UNSET:
            field_dict["description"] = description
        if execution_error_state is not UNSET:
            field_dict["executionErrorState"] = execution_error_state
        if first_firing_start is not UNSET:
            field_dict["firstFiringStart"] = first_firing_start
        if fully_silenced is not UNSET:
            field_dict["fullySilenced"] = fully_silenced
        if header is not UNSET:
            field_dict["header"] = header
        if interval is not UNSET:
            field_dict["interval"] = interval
        if is_paused is not UNSET:
            field_dict["isPaused"] = is_paused
        if is_provisioned is not UNSET:
            field_dict["isProvisioned"] = is_provisioned
        if labels_mapping is not UNSET:
            field_dict["labelsMapping"] = labels_mapping
        if last_evaluation_error is not UNSET:
            field_dict["lastEvaluationError"] = last_evaluation_error
        if last_evaluation_error_formatted is not UNSET:
            field_dict["lastEvaluationErrorFormatted"] = last_evaluation_error_formatted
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
        if measurement_type is not UNSET:
            field_dict["measurementType"] = measurement_type
        if min_evaluation_duration_seconds is not UNSET:
            field_dict["minEvaluationDurationSeconds"] = min_evaluation_duration_seconds
        if monitor_id is not UNSET:
            field_dict["monitorId"] = monitor_id
        if no_data_state is not UNSET:
            field_dict["noDataState"] = no_data_state
        if origin_id is not UNSET:
            field_dict["originId"] = origin_id
        if origin_type is not UNSET:
            field_dict["originType"] = origin_type
        if reducer is not UNSET:
            field_dict["reducer"] = reducer
        if severity is not UNSET:
            field_dict["severity"] = severity
        if silenced is not UNSET:
            field_dict["silenced"] = silenced
        if silences is not UNSET:
            field_dict["silences"] = silences
        if state is not UNSET:
            field_dict["state"] = state
        if template is not UNSET:
            field_dict["template"] = template
        if title is not UNSET:
            field_dict["title"] = title
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.formatted_evaluation_error import FormattedEvaluationError
        from ..models.monitor_trigger import MonitorTrigger
        from ..models.silence import Silence
        from ..models.string_map import StringMap

        d = dict(src_dict)
        alerting_count = d.pop("alertingCount", UNSET)

        avg_evaluation_duration_seconds = d.pop("avgEvaluationDurationSeconds", UNSET)

        category = d.pop("category", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset) or _created_at is None:
            created_at = UNSET
        else:
            created_at = parse_datetime(_created_at)

        created_by = d.pop("createdBy", UNSET)

        created_by_email = d.pop("createdByEmail", UNSET)

        description = d.pop("description", UNSET)

        execution_error_state = d.pop("executionErrorState", UNSET)

        _first_firing_start = d.pop("firstFiringStart", UNSET)
        first_firing_start: datetime.datetime | Unset
        if isinstance(_first_firing_start, Unset) or _first_firing_start is None:
            first_firing_start = UNSET
        else:
            first_firing_start = parse_datetime(_first_firing_start)

        fully_silenced = d.pop("fullySilenced", UNSET)

        header = d.pop("header", UNSET)

        interval = d.pop("interval", UNSET)

        is_paused = d.pop("isPaused", UNSET)

        is_provisioned = d.pop("isProvisioned", UNSET)

        _labels_mapping = d.pop("labelsMapping", UNSET)
        labels_mapping: StringMap | Unset
        if isinstance(_labels_mapping, Unset) or _labels_mapping is None:
            labels_mapping = UNSET
        else:
            labels_mapping = StringMap.from_dict(_labels_mapping)

        last_evaluation_error = d.pop("lastEvaluationError", UNSET)

        _last_evaluation_error_formatted = d.pop("lastEvaluationErrorFormatted", UNSET)
        last_evaluation_error_formatted: FormattedEvaluationError | Unset
        if isinstance(_last_evaluation_error_formatted, Unset) or _last_evaluation_error_formatted is None:
            last_evaluation_error_formatted = UNSET
        else:
            last_evaluation_error_formatted = FormattedEvaluationError.from_dict(_last_evaluation_error_formatted)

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

        measurement_type = d.pop("measurementType", UNSET)

        min_evaluation_duration_seconds = d.pop("minEvaluationDurationSeconds", UNSET)

        monitor_id = d.pop("monitorId", UNSET)

        no_data_state = d.pop("noDataState", UNSET)

        origin_id = d.pop("originId", UNSET)

        origin_type = d.pop("originType", UNSET)

        reducer = d.pop("reducer", UNSET)

        severity = d.pop("severity", UNSET)

        silenced = d.pop("silenced", UNSET)

        _silences = d.pop("silences", UNSET)
        silences: list[Silence] | Unset = UNSET
        if _silences is not UNSET:
            silences = []
            for silences_item_data in _silences:
                silences_item = Silence.from_dict(silences_item_data)

                silences.append(silences_item)

        state = d.pop("state", UNSET)

        template = d.pop("template", UNSET)

        title = d.pop("title", UNSET)

        _trigger = d.pop("trigger", UNSET)
        trigger: MonitorTrigger | Unset
        if isinstance(_trigger, Unset) or _trigger is None:
            trigger = UNSET
        else:
            trigger = MonitorTrigger.from_dict(_trigger)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset) or _updated_at is None:
            updated_at = UNSET
        else:
            updated_at = parse_datetime(_updated_at)

        _uuid = d.pop("uuid", UNSET)
        uuid: UUID | Unset
        if isinstance(_uuid, Unset) or _uuid is None:
            uuid = UNSET
        else:
            uuid = UUID(_uuid)

        monitor_summary_item = cls(
            alerting_count=alerting_count,
            avg_evaluation_duration_seconds=avg_evaluation_duration_seconds,
            category=category,
            created_at=created_at,
            created_by=created_by,
            created_by_email=created_by_email,
            description=description,
            execution_error_state=execution_error_state,
            first_firing_start=first_firing_start,
            fully_silenced=fully_silenced,
            header=header,
            interval=interval,
            is_paused=is_paused,
            is_provisioned=is_provisioned,
            labels_mapping=labels_mapping,
            last_evaluation_error=last_evaluation_error,
            last_evaluation_error_formatted=last_evaluation_error_formatted,
            last_evaluation_error_timestamp=last_evaluation_error_timestamp,
            last_evaluation_timestamp=last_evaluation_timestamp,
            last_firing_start=last_firing_start,
            last_resolved=last_resolved,
            last_state_start=last_state_start,
            max_evaluation_duration_seconds=max_evaluation_duration_seconds,
            measurement_type=measurement_type,
            min_evaluation_duration_seconds=min_evaluation_duration_seconds,
            monitor_id=monitor_id,
            no_data_state=no_data_state,
            origin_id=origin_id,
            origin_type=origin_type,
            reducer=reducer,
            severity=severity,
            silenced=silenced,
            silences=silences,
            state=state,
            template=template,
            title=title,
            trigger=trigger,
            updated_at=updated_at,
            uuid=uuid,
        )

        monitor_summary_item.additional_properties = d
        return monitor_summary_item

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
