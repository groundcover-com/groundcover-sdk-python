from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CIRunIsTheRootSpanOfOneWorkflowRunAttempt")


@_attrs_define
class CIRunIsTheRootSpanOfOneWorkflowRunAttempt:
    """
    Attributes:
        field_time (str):
        cicd_pipeline_run_attempt (str):
        cicd_pipeline_run_trigger (str):
        duration_seconds (float):
        instance (str):
        namespace (str):
        return_code (str):
        source (str):
        span_id (str):
        trace_id (str):
        vcs_ref_head_name (str):
        workload (str):
        cicd_commit_author_name (str | Unset):
        cicd_level (str | Unset):
        cicd_pipeline_run_created_at (str | Unset):
        cicd_pipeline_run_triggering_actor (str | Unset):
        cicd_pipeline_run_url_full (str | Unset):
        cicd_tests_total (str | Unset):
        parent_id (str | Unset):
        span_name (str | Unset):
        vcs_change_id (str | Unset):
        vcs_ref_base_name (str | Unset):
        vcs_ref_head_revision (str | Unset):
    """

    field_time: str
    cicd_pipeline_run_attempt: str
    cicd_pipeline_run_trigger: str
    duration_seconds: float
    instance: str
    namespace: str
    return_code: str
    source: str
    span_id: str
    trace_id: str
    vcs_ref_head_name: str
    workload: str
    cicd_commit_author_name: str | Unset = UNSET
    cicd_level: str | Unset = UNSET
    cicd_pipeline_run_created_at: str | Unset = UNSET
    cicd_pipeline_run_triggering_actor: str | Unset = UNSET
    cicd_pipeline_run_url_full: str | Unset = UNSET
    cicd_tests_total: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    span_name: str | Unset = UNSET
    vcs_change_id: str | Unset = UNSET
    vcs_ref_base_name: str | Unset = UNSET
    vcs_ref_head_revision: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_time = self.field_time

        cicd_pipeline_run_attempt = self.cicd_pipeline_run_attempt

        cicd_pipeline_run_trigger = self.cicd_pipeline_run_trigger

        duration_seconds = self.duration_seconds

        instance = self.instance

        namespace = self.namespace

        return_code = self.return_code

        source = self.source

        span_id = self.span_id

        trace_id = self.trace_id

        vcs_ref_head_name = self.vcs_ref_head_name

        workload = self.workload

        cicd_commit_author_name = self.cicd_commit_author_name

        cicd_level = self.cicd_level

        cicd_pipeline_run_created_at = self.cicd_pipeline_run_created_at

        cicd_pipeline_run_triggering_actor = self.cicd_pipeline_run_triggering_actor

        cicd_pipeline_run_url_full = self.cicd_pipeline_run_url_full

        cicd_tests_total = self.cicd_tests_total

        parent_id = self.parent_id

        span_name = self.span_name

        vcs_change_id = self.vcs_change_id

        vcs_ref_base_name = self.vcs_ref_base_name

        vcs_ref_head_revision = self.vcs_ref_head_revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_time": field_time,
                "cicd.pipeline.run.attempt": cicd_pipeline_run_attempt,
                "cicd.pipeline.run.trigger": cicd_pipeline_run_trigger,
                "duration_seconds": duration_seconds,
                "instance": instance,
                "namespace": namespace,
                "return_code": return_code,
                "source": source,
                "span_id": span_id,
                "trace_id": trace_id,
                "vcs.ref.head.name": vcs_ref_head_name,
                "workload": workload,
            }
        )
        if cicd_commit_author_name is not UNSET:
            field_dict["cicd.commit.author.name"] = cicd_commit_author_name
        if cicd_level is not UNSET:
            field_dict["cicd.level"] = cicd_level
        if cicd_pipeline_run_created_at is not UNSET:
            field_dict["cicd.pipeline.run.created_at"] = cicd_pipeline_run_created_at
        if cicd_pipeline_run_triggering_actor is not UNSET:
            field_dict["cicd.pipeline.run.triggering_actor"] = cicd_pipeline_run_triggering_actor
        if cicd_pipeline_run_url_full is not UNSET:
            field_dict["cicd.pipeline.run.url.full"] = cicd_pipeline_run_url_full
        if cicd_tests_total is not UNSET:
            field_dict["cicd.tests.total"] = cicd_tests_total
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if span_name is not UNSET:
            field_dict["span_name"] = span_name
        if vcs_change_id is not UNSET:
            field_dict["vcs.change.id"] = vcs_change_id
        if vcs_ref_base_name is not UNSET:
            field_dict["vcs.ref.base.name"] = vcs_ref_base_name
        if vcs_ref_head_revision is not UNSET:
            field_dict["vcs.ref.head.revision"] = vcs_ref_head_revision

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

        cicd_pipeline_run_attempt = d.pop("cicd.pipeline.run.attempt")

        cicd_pipeline_run_trigger = d.pop("cicd.pipeline.run.trigger")

        duration_seconds = d.pop("duration_seconds")

        instance = d.pop("instance")

        namespace = d.pop("namespace")

        return_code = d.pop("return_code")

        source = d.pop("source")

        span_id = d.pop("span_id")

        trace_id = d.pop("trace_id")

        vcs_ref_head_name = d.pop("vcs.ref.head.name")

        workload = d.pop("workload")

        cicd_commit_author_name = d.pop("cicd.commit.author.name", UNSET)

        cicd_level = d.pop("cicd.level", UNSET)

        cicd_pipeline_run_created_at = d.pop("cicd.pipeline.run.created_at", UNSET)

        cicd_pipeline_run_triggering_actor = d.pop("cicd.pipeline.run.triggering_actor", UNSET)

        cicd_pipeline_run_url_full = d.pop("cicd.pipeline.run.url.full", UNSET)

        cicd_tests_total = d.pop("cicd.tests.total", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        span_name = d.pop("span_name", UNSET)

        vcs_change_id = d.pop("vcs.change.id", UNSET)

        vcs_ref_base_name = d.pop("vcs.ref.base.name", UNSET)

        vcs_ref_head_revision = d.pop("vcs.ref.head.revision", UNSET)

        ci_run_is_the_root_span_of_one_workflow_run_attempt = cls(
            field_time=field_time,
            cicd_pipeline_run_attempt=cicd_pipeline_run_attempt,
            cicd_pipeline_run_trigger=cicd_pipeline_run_trigger,
            duration_seconds=duration_seconds,
            instance=instance,
            namespace=namespace,
            return_code=return_code,
            source=source,
            span_id=span_id,
            trace_id=trace_id,
            vcs_ref_head_name=vcs_ref_head_name,
            workload=workload,
            cicd_commit_author_name=cicd_commit_author_name,
            cicd_level=cicd_level,
            cicd_pipeline_run_created_at=cicd_pipeline_run_created_at,
            cicd_pipeline_run_triggering_actor=cicd_pipeline_run_triggering_actor,
            cicd_pipeline_run_url_full=cicd_pipeline_run_url_full,
            cicd_tests_total=cicd_tests_total,
            parent_id=parent_id,
            span_name=span_name,
            vcs_change_id=vcs_change_id,
            vcs_ref_base_name=vcs_ref_base_name,
            vcs_ref_head_revision=vcs_ref_head_revision,
        )

        ci_run_is_the_root_span_of_one_workflow_run_attempt.additional_properties = d
        return ci_run_is_the_root_span_of_one_workflow_run_attempt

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
