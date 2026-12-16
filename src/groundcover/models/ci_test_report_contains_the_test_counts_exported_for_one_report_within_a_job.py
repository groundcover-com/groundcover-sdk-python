from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CITestReportContainsTheTestCountsExportedForOneReportWithinAJob")


@_attrs_define
class CITestReportContainsTheTestCountsExportedForOneReportWithinAJob:
    """
    Attributes:
        field_time (str):
        cicd_tests_errors (str):
        cicd_tests_failed (str):
        cicd_tests_total (str):
        duration_seconds (float):
        return_code (str):
        source (str):
        span_id (str):
        trace_id (str):
        cicd_level (str | Unset):
        parent_id (str | Unset):
        span_name (str | Unset):
    """

    field_time: str
    cicd_tests_errors: str
    cicd_tests_failed: str
    cicd_tests_total: str
    duration_seconds: float
    return_code: str
    source: str
    span_id: str
    trace_id: str
    cicd_level: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    span_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_time = self.field_time

        cicd_tests_errors = self.cicd_tests_errors

        cicd_tests_failed = self.cicd_tests_failed

        cicd_tests_total = self.cicd_tests_total

        duration_seconds = self.duration_seconds

        return_code = self.return_code

        source = self.source

        span_id = self.span_id

        trace_id = self.trace_id

        cicd_level = self.cicd_level

        parent_id = self.parent_id

        span_name = self.span_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "_time": field_time,
                "cicd.tests.errors": cicd_tests_errors,
                "cicd.tests.failed": cicd_tests_failed,
                "cicd.tests.total": cicd_tests_total,
                "duration_seconds": duration_seconds,
                "return_code": return_code,
                "source": source,
                "span_id": span_id,
                "trace_id": trace_id,
            }
        )
        if cicd_level is not UNSET:
            field_dict["cicd.level"] = cicd_level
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

        cicd_tests_errors = d.pop("cicd.tests.errors")

        cicd_tests_failed = d.pop("cicd.tests.failed")

        cicd_tests_total = d.pop("cicd.tests.total")

        duration_seconds = d.pop("duration_seconds")

        return_code = d.pop("return_code")

        source = d.pop("source")

        span_id = d.pop("span_id")

        trace_id = d.pop("trace_id")

        cicd_level = d.pop("cicd.level", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        span_name = d.pop("span_name", UNSET)

        ci_test_report_contains_the_test_counts_exported_for_one_report_within_a_job = cls(
            field_time=field_time,
            cicd_tests_errors=cicd_tests_errors,
            cicd_tests_failed=cicd_tests_failed,
            cicd_tests_total=cicd_tests_total,
            duration_seconds=duration_seconds,
            return_code=return_code,
            source=source,
            span_id=span_id,
            trace_id=trace_id,
            cicd_level=cicd_level,
            parent_id=parent_id,
            span_name=span_name,
        )

        ci_test_report_contains_the_test_counts_exported_for_one_report_within_a_job.additional_properties = d
        return ci_test_report_contains_the_test_counts_exported_for_one_report_within_a_job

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
