from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.command_state_is_a_commands_place_in_fleet_managers_lifecycle_status import (
    CommandStateIsACommandsPlaceInFleetManagersLifecycleStatus,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CommandStateIsACommandsPlaceInFleetManagersLifecycle")


@_attrs_define
class CommandStateIsACommandsPlaceInFleetManagersLifecycle:
    """
    Attributes:
        id (str):
        status (CommandStateIsACommandsPlaceInFleetManagersLifecycleStatus):
        error (str | Unset): Why the command failed, such as the agent not reaching the database.
    """

    id: str
    status: CommandStateIsACommandsPlaceInFleetManagersLifecycleStatus
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error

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
        id = d.pop("id")

        status = CommandStateIsACommandsPlaceInFleetManagersLifecycleStatus(d.pop("status"))

        error = d.pop("error", UNSET)

        command_state_is_a_commands_place_in_fleet_managers_lifecycle = cls(
            id=id,
            status=status,
            error=error,
        )

        command_state_is_a_commands_place_in_fleet_managers_lifecycle.additional_properties = d
        return command_state_is_a_commands_place_in_fleet_managers_lifecycle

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
