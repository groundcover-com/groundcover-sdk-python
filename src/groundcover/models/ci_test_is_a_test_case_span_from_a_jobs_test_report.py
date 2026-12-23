from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CITestIsATestCaseSpanFromAJobsTestReport")


@_attrs_define
class CITestIsATestCaseSpanFromAJobsTestReport:
    """
    Attributes:
        field_time (str):
        duration_seconds (float):
        return_code (str):
        source (str):
        span_id (str):
        test_case_name (str): The test's class and its own name: the test's identity.
        trace_id (str):
        cicd_level (str | Unset):
        cicd_pipeline_task_name (str | Unset):
        cicd_test_classname (str | Unset):
        cicd_test_collateral (str | Unset): Whether the framework aborted the test before it ran, as Go's -failfast
            does.
        cicd_test_failure_message (str | Unset):
        cicd_test_leaf (str | Unset): Whether the test has no subtests of its own.
        cicd_test_status (str | Unset):
        instance (str | Unset):
        namespace (str | Unset):
        parent_id (str | Unset):
        span_name (str | Unset):
        test_suite_name (str | Unset):
        vcs_ref_head_name (str | Unset):
        workload (str | Unset):
    """

    field_time: str
    duration_seconds: float
    return_code: str
    source: str
    span_id: str
    test_case_name: str
    trace_id: str
    cicd_level: str | Unset = UNSET
    cicd_pipeline_task_name: str | Unset = UNSET
    cicd_test_classname: str | Unset = UNSET
    cicd_test_collateral: str | Unset = UNSET
    cicd_test_failure_message: str | Unset = UNSET
    cicd_test_leaf: str | Unset = UNSET
    cicd_test_status: str | Unset = UNSET
    instance: str | Unset = UNSET
    namespace: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    span_name: str | Unset = UNSET
    test_suite_name: str | Unset = UNSET
    vcs_ref_head_name: str | Unset = UNSET
    workload: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_time = self.field_time

        duration_seconds = self.duration_seconds

        return_code = self.return_code

        source = self.source

        span_id = self.span_id

        test_case_name = self.test_case_name

        trace_id = self.trace_id

        cicd_level = self.cicd_level

        cicd_pipeline_task_name = self.cicd_pipeline_task_name

        cicd_test_classname = self.cicd_test_classname

        cicd_test_collateral = self.cicd_test_collateral

        cicd_test_failure_message = self.cicd_test_failure_message

        cicd_test_leaf = self.cicd_test_leaf

        cicd_test_status = self.cicd_test_status

        instance = self.instance

        namespace = self.namespace

        parent_id = self.parent_id

        span_name = self.span_name

        test_suite_name = self.test_suite_name

        vcs_ref_head_name = self.vcs_ref_head_name

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_time": field_time,
                "duration_seconds": duration_seconds,
                "return_code": return_code,
                "source": source,
                "span_id": span_id,
                "test.case.name": test_case_name,
                "trace_id": trace_id,
            }
        )
        if cicd_level is not UNSET:
            field_dict["cicd.level"] = cicd_level
        if cicd_pipeline_task_name is not UNSET:
            field_dict["cicd.pipeline.task.name"] = cicd_pipeline_task_name
        if cicd_test_classname is not UNSET:
            field_dict["cicd.test.classname"] = cicd_test_classname
        if cicd_test_collateral is not UNSET:
            field_dict["cicd.test.collateral"] = cicd_test_collateral
        if cicd_test_failure_message is not UNSET:
            field_dict["cicd.test.failure.message"] = cicd_test_failure_message
        if cicd_test_leaf is not UNSET:
            field_dict["cicd.test.leaf"] = cicd_test_leaf
        if cicd_test_status is not UNSET:
            field_dict["cicd.test.status"] = cicd_test_status
        if instance is not UNSET:
            field_dict["instance"] = instance
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if span_name is not UNSET:
            field_dict["span_name"] = span_name
        if test_suite_name is not UNSET:
            field_dict["test.suite.name"] = test_suite_name
        if vcs_ref_head_name is not UNSET:
            field_dict["vcs.ref.head.name"] = vcs_ref_head_name
        if workload is not UNSET:
            field_dict["workload"] = workload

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

        duration_seconds = d.pop("duration_seconds")

        return_code = d.pop("return_code")

        source = d.pop("source")

        span_id = d.pop("span_id")

        test_case_name = d.pop("test.case.name")

        trace_id = d.pop("trace_id")

        cicd_level = d.pop("cicd.level", UNSET)

        cicd_pipeline_task_name = d.pop("cicd.pipeline.task.name", UNSET)

        cicd_test_classname = d.pop("cicd.test.classname", UNSET)

        cicd_test_collateral = d.pop("cicd.test.collateral", UNSET)

        cicd_test_failure_message = d.pop("cicd.test.failure.message", UNSET)

        cicd_test_leaf = d.pop("cicd.test.leaf", UNSET)

        cicd_test_status = d.pop("cicd.test.status", UNSET)

        instance = d.pop("instance", UNSET)

        namespace = d.pop("namespace", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        span_name = d.pop("span_name", UNSET)

        test_suite_name = d.pop("test.suite.name", UNSET)

        vcs_ref_head_name = d.pop("vcs.ref.head.name", UNSET)

        workload = d.pop("workload", UNSET)

        ci_test_is_a_test_case_span_from_a_jobs_test_report = cls(
            field_time=field_time,
            duration_seconds=duration_seconds,
            return_code=return_code,
            source=source,
            span_id=span_id,
            test_case_name=test_case_name,
            trace_id=trace_id,
            cicd_level=cicd_level,
            cicd_pipeline_task_name=cicd_pipeline_task_name,
            cicd_test_classname=cicd_test_classname,
            cicd_test_collateral=cicd_test_collateral,
            cicd_test_failure_message=cicd_test_failure_message,
            cicd_test_leaf=cicd_test_leaf,
            cicd_test_status=cicd_test_status,
            instance=instance,
            namespace=namespace,
            parent_id=parent_id,
            span_name=span_name,
            test_suite_name=test_suite_name,
            vcs_ref_head_name=vcs_ref_head_name,
            workload=workload,
        )

        ci_test_is_a_test_case_span_from_a_jobs_test_report.additional_properties = d
        return ci_test_is_a_test_case_span_from_a_jobs_test_report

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
