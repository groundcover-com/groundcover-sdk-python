from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CIJobIsAJobSpanWithinAWorkflowRun")


@_attrs_define
class CIJobIsAJobSpanWithinAWorkflowRun:
    """
    Attributes:
        field_time (str):
        cicd_pipeline_task_name (str):
        duration_seconds (float):
        return_code (str):
        source (str):
        span_id (str):
        trace_id (str):
        cicd_level (str | Unset):
        cicd_pipeline_task_queue_seconds (str | Unset):
        cicd_worker_labels (str | Unset):
        parent_id (str | Unset):
        span_name (str | Unset):
    """

    field_time: str
    cicd_pipeline_task_name: str
    duration_seconds: float
    return_code: str
    source: str
    span_id: str
    trace_id: str
    cicd_level: str | Unset = UNSET
    cicd_pipeline_task_queue_seconds: str | Unset = UNSET
    cicd_worker_labels: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    span_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_time = self.field_time

        cicd_pipeline_task_name = self.cicd_pipeline_task_name

        duration_seconds = self.duration_seconds

        return_code = self.return_code

        source = self.source

        span_id = self.span_id

        trace_id = self.trace_id

        cicd_level = self.cicd_level

        cicd_pipeline_task_queue_seconds = self.cicd_pipeline_task_queue_seconds

        cicd_worker_labels = self.cicd_worker_labels

        parent_id = self.parent_id

        span_name = self.span_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_time": field_time,
                "cicd.pipeline.task.name": cicd_pipeline_task_name,
                "duration_seconds": duration_seconds,
                "return_code": return_code,
                "source": source,
                "span_id": span_id,
                "trace_id": trace_id,
            }
        )
        if cicd_level is not UNSET:
            field_dict["cicd.level"] = cicd_level
        if cicd_pipeline_task_queue_seconds is not UNSET:
            field_dict["cicd.pipeline.task.queue_seconds"] = cicd_pipeline_task_queue_seconds
        if cicd_worker_labels is not UNSET:
            field_dict["cicd.worker.labels"] = cicd_worker_labels
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if span_name is not UNSET:
            field_dict["span_name"] = span_name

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
        field_time = d.pop("_time")

        cicd_pipeline_task_name = d.pop("cicd.pipeline.task.name")

        duration_seconds = d.pop("duration_seconds")

        return_code = d.pop("return_code")

        source = d.pop("source")

        span_id = d.pop("span_id")

        trace_id = d.pop("trace_id")

        cicd_level = d.pop("cicd.level", UNSET)

        cicd_pipeline_task_queue_seconds = d.pop("cicd.pipeline.task.queue_seconds", UNSET)

        cicd_worker_labels = d.pop("cicd.worker.labels", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        span_name = d.pop("span_name", UNSET)

        ci_job_is_a_job_span_within_a_workflow_run = cls(
            field_time=field_time,
            cicd_pipeline_task_name=cicd_pipeline_task_name,
            duration_seconds=duration_seconds,
            return_code=return_code,
            source=source,
            span_id=span_id,
            trace_id=trace_id,
            cicd_level=cicd_level,
            cicd_pipeline_task_queue_seconds=cicd_pipeline_task_queue_seconds,
            cicd_worker_labels=cicd_worker_labels,
            parent_id=parent_id,
            span_name=span_name,
        )

        ci_job_is_a_job_span_within_a_workflow_run.additional_properties = d
        return ci_job_is_a_job_span_within_a_workflow_run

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
