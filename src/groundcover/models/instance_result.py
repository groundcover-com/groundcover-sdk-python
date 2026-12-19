from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.instance_result_labels import InstanceResultLabels
    from ..models.monitor_model_with_legacy_fields import MonitorModelWithLegacyFields
    from ..models.monitor_trigger import MonitorTrigger
    from ..models.sample_pair import SamplePair
    from ..models.silence import Silence
    from ..models.string_map import StringMap


T = TypeVar("T", bound="InstanceResult")


@_attrs_define
class InstanceResult:
    """
    Attributes:
        active (bool | Unset):
        alerting_percent (float | Unset):
        category (str | Unset):
        context_labels (list[str] | Unset):
        created_at (datetime.datetime | Unset):
        created_by (int | Unset):
        created_by_email (str | Unset):
        description (str | Unset):
        execution_error_state (str | Unset): Taken from https://github.com/grafana/grafana-api-golang-
            client/blob/master/alerting_alert_rule.go#L48-L58
        fingerprint (str | Unset):
        first_firing_start (datetime.datetime | Unset):
        header (str | Unset):
        instance_id (str | Unset):
        interval (Any | Unset): MonitorInterval is embedded in other types, not directly exposed
        is_paused (bool | Unset):
        labels (InstanceResultLabels | Unset):
        labels_mapping (StringMap | Unset):
        last_firing_start (datetime.datetime | Unset):
        last_resolved (datetime.datetime | Unset):
        last_state_start (datetime.datetime | Unset):
        measurement_type (str | Unset):
        model (MonitorModelWithLegacyFields | Unset):
        monitor_id (str | Unset):
        no_data_state (str | Unset):
        reducer (str | Unset):
        resource_labels (list[str] | Unset):
        severity (str | Unset):
        silenced (bool | Unset):
        silences (list[Silence] | Unset):
        state (str | Unset):
        template (str | Unset):
        threshold_input_velocity (list[SamplePair] | Unset):
        title (str | Unset):
        trigger (MonitorTrigger | Unset):
        updated_at (datetime.datetime | Unset):
        velocity (list[SamplePair] | Unset):
    """

    active: bool | Unset = UNSET
    alerting_percent: float | Unset = UNSET
    category: str | Unset = UNSET
    context_labels: list[str] | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    created_by: int | Unset = UNSET
    created_by_email: str | Unset = UNSET
    description: str | Unset = UNSET
    execution_error_state: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    first_firing_start: datetime.datetime | Unset = UNSET
    header: str | Unset = UNSET
    instance_id: str | Unset = UNSET
    interval: Any | Unset = UNSET
    is_paused: bool | Unset = UNSET
    labels: InstanceResultLabels | Unset = UNSET
    labels_mapping: StringMap | Unset = UNSET
    last_firing_start: datetime.datetime | Unset = UNSET
    last_resolved: datetime.datetime | Unset = UNSET
    last_state_start: datetime.datetime | Unset = UNSET
    measurement_type: str | Unset = UNSET
    model: MonitorModelWithLegacyFields | Unset = UNSET
    monitor_id: str | Unset = UNSET
    no_data_state: str | Unset = UNSET
    reducer: str | Unset = UNSET
    resource_labels: list[str] | Unset = UNSET
    severity: str | Unset = UNSET
    silenced: bool | Unset = UNSET
    silences: list[Silence] | Unset = UNSET
    state: str | Unset = UNSET
    template: str | Unset = UNSET
    threshold_input_velocity: list[SamplePair] | Unset = UNSET
    title: str | Unset = UNSET
    trigger: MonitorTrigger | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    velocity: list[SamplePair] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        alerting_percent = self.alerting_percent

        category = self.category

        context_labels: list[str] | Unset = UNSET
        if not isinstance(self.context_labels, Unset):
            context_labels = self.context_labels

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by = self.created_by

        created_by_email = self.created_by_email

        description = self.description

        execution_error_state = self.execution_error_state

        fingerprint = self.fingerprint

        first_firing_start: str | Unset = UNSET
        if not isinstance(self.first_firing_start, Unset):
            first_firing_start = self.first_firing_start.isoformat()

        header = self.header

        instance_id = self.instance_id

        interval = self.interval

        is_paused = self.is_paused

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        labels_mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels_mapping, Unset):
            labels_mapping = self.labels_mapping.to_dict()

        last_firing_start: str | Unset = UNSET
        if not isinstance(self.last_firing_start, Unset):
            last_firing_start = self.last_firing_start.isoformat()

        last_resolved: str | Unset = UNSET
        if not isinstance(self.last_resolved, Unset):
            last_resolved = self.last_resolved.isoformat()

        last_state_start: str | Unset = UNSET
        if not isinstance(self.last_state_start, Unset):
            last_state_start = self.last_state_start.isoformat()

        measurement_type = self.measurement_type

        model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model.to_dict()

        monitor_id = self.monitor_id

        no_data_state = self.no_data_state

        reducer = self.reducer

        resource_labels: list[str] | Unset = UNSET
        if not isinstance(self.resource_labels, Unset):
            resource_labels = self.resource_labels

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

        threshold_input_velocity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.threshold_input_velocity, Unset):
            threshold_input_velocity = []
            for threshold_input_velocity_item_data in self.threshold_input_velocity:
                threshold_input_velocity_item = threshold_input_velocity_item_data.to_dict()
                threshold_input_velocity.append(threshold_input_velocity_item)

        title = self.title

        trigger: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        velocity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.velocity, Unset):
            velocity = []
            for velocity_item_data in self.velocity:
                velocity_item = velocity_item_data.to_dict()
                velocity.append(velocity_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if alerting_percent is not UNSET:
            field_dict["alertingPercent"] = alerting_percent
        if category is not UNSET:
            field_dict["category"] = category
        if context_labels is not UNSET:
            field_dict["contextLabels"] = context_labels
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
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if first_firing_start is not UNSET:
            field_dict["firstFiringStart"] = first_firing_start
        if header is not UNSET:
            field_dict["header"] = header
        if instance_id is not UNSET:
            field_dict["instanceId"] = instance_id
        if interval is not UNSET:
            field_dict["interval"] = interval
        if is_paused is not UNSET:
            field_dict["isPaused"] = is_paused
        if labels is not UNSET:
            field_dict["labels"] = labels
        if labels_mapping is not UNSET:
            field_dict["labelsMapping"] = labels_mapping
        if last_firing_start is not UNSET:
            field_dict["lastFiringStart"] = last_firing_start
        if last_resolved is not UNSET:
            field_dict["lastResolved"] = last_resolved
        if last_state_start is not UNSET:
            field_dict["lastStateStart"] = last_state_start
        if measurement_type is not UNSET:
            field_dict["measurementType"] = measurement_type
        if model is not UNSET:
            field_dict["model"] = model
        if monitor_id is not UNSET:
            field_dict["monitorId"] = monitor_id
        if no_data_state is not UNSET:
            field_dict["noDataState"] = no_data_state
        if reducer is not UNSET:
            field_dict["reducer"] = reducer
        if resource_labels is not UNSET:
            field_dict["resourceLabels"] = resource_labels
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
        if threshold_input_velocity is not UNSET:
            field_dict["thresholdInputVelocity"] = threshold_input_velocity
        if title is not UNSET:
            field_dict["title"] = title
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if velocity is not UNSET:
            field_dict["velocity"] = velocity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.instance_result_labels import InstanceResultLabels
        from ..models.monitor_model_with_legacy_fields import MonitorModelWithLegacyFields
        from ..models.monitor_trigger import MonitorTrigger
        from ..models.sample_pair import SamplePair
        from ..models.silence import Silence
        from ..models.string_map import StringMap

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        alerting_percent = d.pop("alertingPercent", UNSET)

        category = d.pop("category", UNSET)

        context_labels = cast(list[str], d.pop("contextLabels", UNSET))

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

        fingerprint = d.pop("fingerprint", UNSET)

        _first_firing_start = d.pop("firstFiringStart", UNSET)
        first_firing_start: datetime.datetime | Unset
        if isinstance(_first_firing_start, Unset) or _first_firing_start is None:
            first_firing_start = UNSET
        else:
            first_firing_start = parse_datetime(_first_firing_start)

        header = d.pop("header", UNSET)

        instance_id = d.pop("instanceId", UNSET)

        interval = d.pop("interval", UNSET)

        is_paused = d.pop("isPaused", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: InstanceResultLabels | Unset
        if isinstance(_labels, Unset) or _labels is None:
            labels = UNSET
        else:
            labels = InstanceResultLabels.from_dict(_labels)

        _labels_mapping = d.pop("labelsMapping", UNSET)
        labels_mapping: StringMap | Unset
        if isinstance(_labels_mapping, Unset) or _labels_mapping is None:
            labels_mapping = UNSET
        else:
            labels_mapping = StringMap.from_dict(_labels_mapping)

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

        measurement_type = d.pop("measurementType", UNSET)

        _model = d.pop("model", UNSET)
        model: MonitorModelWithLegacyFields | Unset
        if isinstance(_model, Unset) or _model is None:
            model = UNSET
        else:
            model = MonitorModelWithLegacyFields.from_dict(_model)

        monitor_id = d.pop("monitorId", UNSET)

        no_data_state = d.pop("noDataState", UNSET)

        reducer = d.pop("reducer", UNSET)

        resource_labels = cast(list[str], d.pop("resourceLabels", UNSET))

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

        _threshold_input_velocity = d.pop("thresholdInputVelocity", UNSET)
        threshold_input_velocity: list[SamplePair] | Unset = UNSET
        if _threshold_input_velocity is not UNSET:
            threshold_input_velocity = []
            for threshold_input_velocity_item_data in _threshold_input_velocity:
                threshold_input_velocity_item = SamplePair.from_dict(threshold_input_velocity_item_data)

                threshold_input_velocity.append(threshold_input_velocity_item)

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

        _velocity = d.pop("velocity", UNSET)
        velocity: list[SamplePair] | Unset = UNSET
        if _velocity is not UNSET:
            velocity = []
            for velocity_item_data in _velocity:
                velocity_item = SamplePair.from_dict(velocity_item_data)

                velocity.append(velocity_item)

        instance_result = cls(
            active=active,
            alerting_percent=alerting_percent,
            category=category,
            context_labels=context_labels,
            created_at=created_at,
            created_by=created_by,
            created_by_email=created_by_email,
            description=description,
            execution_error_state=execution_error_state,
            fingerprint=fingerprint,
            first_firing_start=first_firing_start,
            header=header,
            instance_id=instance_id,
            interval=interval,
            is_paused=is_paused,
            labels=labels,
            labels_mapping=labels_mapping,
            last_firing_start=last_firing_start,
            last_resolved=last_resolved,
            last_state_start=last_state_start,
            measurement_type=measurement_type,
            model=model,
            monitor_id=monitor_id,
            no_data_state=no_data_state,
            reducer=reducer,
            resource_labels=resource_labels,
            severity=severity,
            silenced=silenced,
            silences=silences,
            state=state,
            template=template,
            threshold_input_velocity=threshold_input_velocity,
            title=title,
            trigger=trigger,
            updated_at=updated_at,
            velocity=velocity,
        )

        instance_result.additional_properties = d
        return instance_result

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
