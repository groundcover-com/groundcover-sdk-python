from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group import Group


T = TypeVar("T", bound="AdvancedDataScopeDefinesFineGrainedDataScopingRules")


@_attrs_define
class AdvancedDataScopeDefinesFineGrainedDataScopingRules:
    """
    Attributes:
        cloud_cost (Group | Unset):
        dbm (Group | Unset):
        events (Group | Unset):
        logs (Group | Unset):
        metrics (Group | Unset):
        monitors (Group | Unset):
        rum (Group | Unset):
        traces (Group | Unset):
        workloads (Group | Unset):
    """

    cloud_cost: Group | Unset = UNSET
    dbm: Group | Unset = UNSET
    events: Group | Unset = UNSET
    logs: Group | Unset = UNSET
    metrics: Group | Unset = UNSET
    monitors: Group | Unset = UNSET
    rum: Group | Unset = UNSET
    traces: Group | Unset = UNSET
    workloads: Group | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cloud_cost, Unset):
            cloud_cost = self.cloud_cost.to_dict()

        dbm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dbm, Unset):
            dbm = self.dbm.to_dict()

        events: dict[str, Any] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = self.events.to_dict()

        logs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.logs, Unset):
            logs = self.logs.to_dict()

        metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics, Unset):
            metrics = self.metrics.to_dict()

        monitors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.monitors, Unset):
            monitors = self.monitors.to_dict()

        rum: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rum, Unset):
            rum = self.rum.to_dict()

        traces: dict[str, Any] | Unset = UNSET
        if not isinstance(self.traces, Unset):
            traces = self.traces.to_dict()

        workloads: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workloads, Unset):
            workloads = self.workloads.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cloud_cost is not UNSET:
            field_dict["cloudCost"] = cloud_cost
        if dbm is not UNSET:
            field_dict["dbm"] = dbm
        if events is not UNSET:
            field_dict["events"] = events
        if logs is not UNSET:
            field_dict["logs"] = logs
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if monitors is not UNSET:
            field_dict["monitors"] = monitors
        if rum is not UNSET:
            field_dict["rum"] = rum
        if traces is not UNSET:
            field_dict["traces"] = traces
        if workloads is not UNSET:
            field_dict["workloads"] = workloads

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group import Group

        d = dict(src_dict)
        _cloud_cost = d.pop("cloudCost", UNSET)
        cloud_cost: Group | Unset
        if isinstance(_cloud_cost, Unset) or _cloud_cost is None:
            cloud_cost = UNSET
        else:
            cloud_cost = Group.from_dict(_cloud_cost)

        _dbm = d.pop("dbm", UNSET)
        dbm: Group | Unset
        if isinstance(_dbm, Unset) or _dbm is None:
            dbm = UNSET
        else:
            dbm = Group.from_dict(_dbm)

        _events = d.pop("events", UNSET)
        events: Group | Unset
        if isinstance(_events, Unset) or _events is None:
            events = UNSET
        else:
            events = Group.from_dict(_events)

        _logs = d.pop("logs", UNSET)
        logs: Group | Unset
        if isinstance(_logs, Unset) or _logs is None:
            logs = UNSET
        else:
            logs = Group.from_dict(_logs)

        _metrics = d.pop("metrics", UNSET)
        metrics: Group | Unset
        if isinstance(_metrics, Unset) or _metrics is None:
            metrics = UNSET
        else:
            metrics = Group.from_dict(_metrics)

        _monitors = d.pop("monitors", UNSET)
        monitors: Group | Unset
        if isinstance(_monitors, Unset) or _monitors is None:
            monitors = UNSET
        else:
            monitors = Group.from_dict(_monitors)

        _rum = d.pop("rum", UNSET)
        rum: Group | Unset
        if isinstance(_rum, Unset) or _rum is None:
            rum = UNSET
        else:
            rum = Group.from_dict(_rum)

        _traces = d.pop("traces", UNSET)
        traces: Group | Unset
        if isinstance(_traces, Unset) or _traces is None:
            traces = UNSET
        else:
            traces = Group.from_dict(_traces)

        _workloads = d.pop("workloads", UNSET)
        workloads: Group | Unset
        if isinstance(_workloads, Unset) or _workloads is None:
            workloads = UNSET
        else:
            workloads = Group.from_dict(_workloads)

        advanced_data_scope_defines_fine_grained_data_scoping_rules = cls(
            cloud_cost=cloud_cost,
            dbm=dbm,
            events=events,
            logs=logs,
            metrics=metrics,
            monitors=monitors,
            rum=rum,
            traces=traces,
            workloads=workloads,
        )

        advanced_data_scope_defines_fine_grained_data_scoping_rules.additional_properties = d
        return advanced_data_scope_defines_fine_grained_data_scoping_rules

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
