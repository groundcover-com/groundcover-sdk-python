from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CITestStatsIsOneTestsExecutionsInOneJobOfOneRepositoryOverATimeRange")


@_attrs_define
class CITestStatsIsOneTestsExecutionsInOneJobOfOneRepositoryOverATimeRange:
    """
    Attributes:
        duration_avg (float | None): Null when no execution that ran has a duration.
        duration_max (float | None): 0, not null, when no execution that ran has a duration: tell that case by a null
            duration_avg.
        executions (int): Executions that ran: skipped ones never started.
        failed (int): Executions that failed or timed out.
        succeeded (int):
        test_case_name (str):
        cicd_pipeline_task_name (str | Unset):
        cicd_test_classname (str | Unset):
        namespace (str | Unset):
        owner (str | Unset): Empty when none of the executions was reported with an owner.
        test_suite_name (str | Unset):
    """

    duration_avg: float | None
    duration_max: float | None
    executions: int
    failed: int
    succeeded: int
    test_case_name: str
    cicd_pipeline_task_name: str | Unset = UNSET
    cicd_test_classname: str | Unset = UNSET
    namespace: str | Unset = UNSET
    owner: str | Unset = UNSET
    test_suite_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duration_avg: float | None
        duration_avg = self.duration_avg

        duration_max: float | None
        duration_max = self.duration_max

        executions = self.executions

        failed = self.failed

        succeeded = self.succeeded

        test_case_name = self.test_case_name

        cicd_pipeline_task_name = self.cicd_pipeline_task_name

        cicd_test_classname = self.cicd_test_classname

        namespace = self.namespace

        owner = self.owner

        test_suite_name = self.test_suite_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "duration_avg": duration_avg,
                "duration_max": duration_max,
                "executions": executions,
                "failed": failed,
                "succeeded": succeeded,
                "test.case.name": test_case_name,
            }
        )
        if cicd_pipeline_task_name is not UNSET:
            field_dict["cicd.pipeline.task.name"] = cicd_pipeline_task_name
        if cicd_test_classname is not UNSET:
            field_dict["cicd.test.classname"] = cicd_test_classname
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if owner is not UNSET:
            field_dict["owner"] = owner
        if test_suite_name is not UNSET:
            field_dict["test.suite.name"] = test_suite_name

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

        def _parse_duration_avg(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_avg = _parse_duration_avg(d.pop("duration_avg"))

        def _parse_duration_max(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_max = _parse_duration_max(d.pop("duration_max"))

        executions = d.pop("executions")

        failed = d.pop("failed")

        succeeded = d.pop("succeeded")

        test_case_name = d.pop("test.case.name")

        cicd_pipeline_task_name = d.pop("cicd.pipeline.task.name", UNSET)

        cicd_test_classname = d.pop("cicd.test.classname", UNSET)

        namespace = d.pop("namespace", UNSET)

        owner = d.pop("owner", UNSET)

        test_suite_name = d.pop("test.suite.name", UNSET)

        ci_test_stats_is_one_tests_executions_in_one_job_of_one_repository_over_a_time_range = cls(
            duration_avg=duration_avg,
            duration_max=duration_max,
            executions=executions,
            failed=failed,
            succeeded=succeeded,
            test_case_name=test_case_name,
            cicd_pipeline_task_name=cicd_pipeline_task_name,
            cicd_test_classname=cicd_test_classname,
            namespace=namespace,
            owner=owner,
            test_suite_name=test_suite_name,
        )

        ci_test_stats_is_one_tests_executions_in_one_job_of_one_repository_over_a_time_range.additional_properties = d
        return ci_test_stats_is_one_tests_executions_in_one_job_of_one_repository_over_a_time_range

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
