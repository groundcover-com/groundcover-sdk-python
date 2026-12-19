from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.batch_update_pause_state_monitors_error import BatchUpdatePauseStateMonitorsError


T = TypeVar("T", bound="BatchUpdatePauseStateMonitorsResponse")


@_attrs_define
class BatchUpdatePauseStateMonitorsResponse:
    """
    Attributes:
        errors (list[BatchUpdatePauseStateMonitorsError] | Unset):
        failed_count (int | Unset):
        updated_count (int | Unset):
    """

    errors: list[BatchUpdatePauseStateMonitorsError] | Unset = UNSET
    failed_count: int | Unset = UNSET
    updated_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)

        failed_count = self.failed_count

        updated_count = self.updated_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if errors is not UNSET:
            field_dict["Errors"] = errors
        if failed_count is not UNSET:
            field_dict["FailedCount"] = failed_count
        if updated_count is not UNSET:
            field_dict["UpdatedCount"] = updated_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.batch_update_pause_state_monitors_error import BatchUpdatePauseStateMonitorsError

        d = dict(src_dict)
        _errors = d.pop("Errors", UNSET)
        errors: list[BatchUpdatePauseStateMonitorsError] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = BatchUpdatePauseStateMonitorsError.from_dict(errors_item_data)

                errors.append(errors_item)

        failed_count = d.pop("FailedCount", UNSET)

        updated_count = d.pop("UpdatedCount", UNSET)

        batch_update_pause_state_monitors_response = cls(
            errors=errors,
            failed_count=failed_count,
            updated_count=updated_count,
        )

        batch_update_pause_state_monitors_response.additional_properties = d
        return batch_update_pause_state_monitors_response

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
