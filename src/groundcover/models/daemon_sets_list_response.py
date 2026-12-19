from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.daemon_set import DaemonSet


T = TypeVar("T", bound="DaemonSetsListResponse")


@_attrs_define
class DaemonSetsListResponse:
    """
    Attributes:
        daemon_sets (list[DaemonSet] | Unset):
    """

    daemon_sets: list[DaemonSet] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        daemon_sets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.daemon_sets, Unset):
            daemon_sets = []
            for daemon_sets_item_data in self.daemon_sets:
                daemon_sets_item = daemon_sets_item_data.to_dict()
                daemon_sets.append(daemon_sets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if daemon_sets is not UNSET:
            field_dict["daemonSets"] = daemon_sets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.daemon_set import DaemonSet

        d = dict(src_dict)
        _daemon_sets = d.pop("daemonSets", UNSET)
        daemon_sets: list[DaemonSet] | Unset = UNSET
        if _daemon_sets is not UNSET:
            daemon_sets = []
            for daemon_sets_item_data in _daemon_sets:
                daemon_sets_item = DaemonSet.from_dict(daemon_sets_item_data)

                daemon_sets.append(daemon_sets_item)

        daemon_sets_list_response = cls(
            daemon_sets=daemon_sets,
        )

        daemon_sets_list_response.additional_properties = d
        return daemon_sets_list_response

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
