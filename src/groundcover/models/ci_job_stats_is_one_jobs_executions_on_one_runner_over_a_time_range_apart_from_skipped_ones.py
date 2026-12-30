from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CIJobStatsIsOneJobsExecutionsOnOneRunnerOverATimeRangeApartFromSkippedOnes")


@_attrs_define
class CIJobStatsIsOneJobsExecutionsOnOneRunnerOverATimeRangeApartFromSkippedOnes:
    """
    Attributes:
        cicd_pipeline_task_name (str):
        duration_avg (float | None): Null when no execution has a duration.
        duration_before (float | None): The average duration in the preceding equal-length period, or null if
            unavailable.
        duration_max (float):
        failed (int): Executions that failed or timed out.
        namespace (str):
        queue_avg (float | None): The average wait for a runner; null when the provider reported none.
        runs (int):
        succeeded (int):
        workload (str):
        cicd_worker_labels (str | Unset):
    """

    cicd_pipeline_task_name: str
    duration_avg: float | None
    duration_before: float | None
    duration_max: float
    failed: int
    namespace: str
    queue_avg: float | None
    runs: int
    succeeded: int
    workload: str
    cicd_worker_labels: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cicd_pipeline_task_name = self.cicd_pipeline_task_name

        duration_avg: float | None
        duration_avg = self.duration_avg

        duration_before: float | None
        duration_before = self.duration_before

        duration_max = self.duration_max

        failed = self.failed

        namespace = self.namespace

        queue_avg: float | None
        queue_avg = self.queue_avg

        runs = self.runs

        succeeded = self.succeeded

        workload = self.workload

        cicd_worker_labels = self.cicd_worker_labels

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cicd.pipeline.task.name": cicd_pipeline_task_name,
                "duration_avg": duration_avg,
                "duration_before": duration_before,
                "duration_max": duration_max,
                "failed": failed,
                "namespace": namespace,
                "queue_avg": queue_avg,
                "runs": runs,
                "succeeded": succeeded,
                "workload": workload,
            }
        )
        if cicd_worker_labels is not UNSET:
            field_dict["cicd.worker.labels"] = cicd_worker_labels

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
        cicd_pipeline_task_name = d.pop("cicd.pipeline.task.name")

        def _parse_duration_avg(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_avg = _parse_duration_avg(d.pop("duration_avg"))

        def _parse_duration_before(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_before = _parse_duration_before(d.pop("duration_before"))

        duration_max = d.pop("duration_max")

        failed = d.pop("failed")

        namespace = d.pop("namespace")

        def _parse_queue_avg(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        queue_avg = _parse_queue_avg(d.pop("queue_avg"))

        runs = d.pop("runs")

        succeeded = d.pop("succeeded")

        workload = d.pop("workload")

        cicd_worker_labels = d.pop("cicd.worker.labels", UNSET)

        ci_job_stats_is_one_jobs_executions_on_one_runner_over_a_time_range_apart_from_skipped_ones = cls(
            cicd_pipeline_task_name=cicd_pipeline_task_name,
            duration_avg=duration_avg,
            duration_before=duration_before,
            duration_max=duration_max,
            failed=failed,
            namespace=namespace,
            queue_avg=queue_avg,
            runs=runs,
            succeeded=succeeded,
            workload=workload,
            cicd_worker_labels=cicd_worker_labels,
        )

        ci_job_stats_is_one_jobs_executions_on_one_runner_over_a_time_range_apart_from_skipped_ones.additional_properties = d
        return ci_job_stats_is_one_jobs_executions_on_one_runner_over_a_time_range_apart_from_skipped_ones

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
