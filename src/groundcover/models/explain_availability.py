from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.explain_availability_reason import ExplainAvailabilityReason
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ExplainAvailability")


@_attrs_define
class ExplainAvailability:
    """
    Attributes:
        available (bool):
        message (str | Unset): What to do about it, for agent_outdated: the outdated agent's release and the release to
            upgrade to.
        reason (ExplainAvailabilityReason | Unset): Why not, when not available.
    """

    available: bool
    message: str | Unset = UNSET
    reason: ExplainAvailabilityReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        message = self.message

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if reason is not UNSET:
            field_dict["reason"] = reason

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
        available = d.pop("available")

        message = d.pop("message", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: ExplainAvailabilityReason | Unset
        if isinstance(_reason, Unset) or _reason is None:
            reason = UNSET
        else:
            reason = ExplainAvailabilityReason(_reason)

        explain_availability = cls(
            available=available,
            message=message,
            reason=reason,
        )

        explain_availability.additional_properties = d
        return explain_availability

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
