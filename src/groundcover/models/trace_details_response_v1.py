from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trace_details_item_v1 import TraceDetailsItemV1


T = TypeVar("T", bound="TraceDetailsResponseV1")


@_attrs_define
class TraceDetailsResponseV1:
    """
    Attributes:
        details (TraceDetailsItemV1 | Unset):
    """

    details: TraceDetailsItemV1 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trace_details_item_v1 import TraceDetailsItemV1

        d = dict(src_dict)
        _details = d.pop("details", UNSET)
        details: TraceDetailsItemV1 | Unset
        if isinstance(_details, Unset) or _details is None:
            details = UNSET
        else:
            details = TraceDetailsItemV1.from_dict(_details)

        trace_details_response_v1 = cls(
            details=details,
        )

        trace_details_response_v1.additional_properties = d
        return trace_details_response_v1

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
