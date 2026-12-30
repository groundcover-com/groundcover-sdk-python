from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CIWorkflowStatsIsOneWorkflowsRunsOverATimeRangeApartFromSkippedOnes")


@_attrs_define
class CIWorkflowStatsIsOneWorkflowsRunsOverATimeRangeApartFromSkippedOnes:
    """
    Attributes:
        branches (int):
        duration_before (float | None): The median duration in the preceding equal-length period, or null if
            unavailable.
        duration_max (float):
        duration_p50 (float | None): Null when no run has a duration.
        duration_p95 (float | None): Null when no run has a duration.
        failed (int): Runs that failed or timed out.
        last_conclusion (str):
        last_run (str): When the latest run started.
        namespace (str):
        runs (int):
        succeeded (int):
        workload (str):
    """

    branches: int
    duration_before: float | None
    duration_max: float
    duration_p50: float | None
    duration_p95: float | None
    failed: int
    last_conclusion: str
    last_run: str
    namespace: str
    runs: int
    succeeded: int
    workload: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        branches = self.branches

        duration_before: float | None
        duration_before = self.duration_before

        duration_max = self.duration_max

        duration_p50: float | None
        duration_p50 = self.duration_p50

        duration_p95: float | None
        duration_p95 = self.duration_p95

        failed = self.failed

        last_conclusion = self.last_conclusion

        last_run = self.last_run

        namespace = self.namespace

        runs = self.runs

        succeeded = self.succeeded

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "branches": branches,
                "duration_before": duration_before,
                "duration_max": duration_max,
                "duration_p50": duration_p50,
                "duration_p95": duration_p95,
                "failed": failed,
                "last_conclusion": last_conclusion,
                "last_run": last_run,
                "namespace": namespace,
                "runs": runs,
                "succeeded": succeeded,
                "workload": workload,
            }
        )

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
        branches = d.pop("branches")

        def _parse_duration_before(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_before = _parse_duration_before(d.pop("duration_before"))

        duration_max = d.pop("duration_max")

        def _parse_duration_p50(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_p50 = _parse_duration_p50(d.pop("duration_p50"))

        def _parse_duration_p95(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_p95 = _parse_duration_p95(d.pop("duration_p95"))

        failed = d.pop("failed")

        last_conclusion = d.pop("last_conclusion")

        last_run = d.pop("last_run")

        namespace = d.pop("namespace")

        runs = d.pop("runs")

        succeeded = d.pop("succeeded")

        workload = d.pop("workload")

        ci_workflow_stats_is_one_workflows_runs_over_a_time_range_apart_from_skipped_ones = cls(
            branches=branches,
            duration_before=duration_before,
            duration_max=duration_max,
            duration_p50=duration_p50,
            duration_p95=duration_p95,
            failed=failed,
            last_conclusion=last_conclusion,
            last_run=last_run,
            namespace=namespace,
            runs=runs,
            succeeded=succeeded,
            workload=workload,
        )

        ci_workflow_stats_is_one_workflows_runs_over_a_time_range_apart_from_skipped_ones.additional_properties = d
        return ci_workflow_stats_is_one_workflows_runs_over_a_time_range_apart_from_skipped_ones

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
