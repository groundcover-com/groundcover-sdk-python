from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cron_job_item import CronJobItem


T = TypeVar("T", bound="CronJobListResponse")


@_attrs_define
class CronJobListResponse:
    """
    Attributes:
        cron_jobs (list[CronJobItem] | Unset):
    """

    cron_jobs: list[CronJobItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cron_jobs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cron_jobs, Unset):
            cron_jobs = []
            for cron_jobs_item_data in self.cron_jobs:
                cron_jobs_item = cron_jobs_item_data.to_dict()
                cron_jobs.append(cron_jobs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cron_jobs is not UNSET:
            field_dict["cronJobs"] = cron_jobs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cron_job_item import CronJobItem

        d = dict(src_dict)
        _cron_jobs = d.pop("cronJobs", UNSET)
        cron_jobs: list[CronJobItem] | Unset = UNSET
        if _cron_jobs is not UNSET:
            cron_jobs = []
            for cron_jobs_item_data in _cron_jobs:
                cron_jobs_item = CronJobItem.from_dict(cron_jobs_item_data)

                cron_jobs.append(cron_jobs_item)

        cron_job_list_response = cls(
            cron_jobs=cron_jobs,
        )

        cron_job_list_response.additional_properties = d
        return cron_job_list_response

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
