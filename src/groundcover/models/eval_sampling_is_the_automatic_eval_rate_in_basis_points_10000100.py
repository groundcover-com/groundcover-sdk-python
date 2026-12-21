from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvalSamplingIsTheAutomaticEvalRateInBasisPoints10000100")


@_attrs_define
class EvalSamplingIsTheAutomaticEvalRateInBasisPoints10000100:
    """
    Attributes:
        sampling_rate_bps (int):
    """

    sampling_rate_bps: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sampling_rate_bps = self.sampling_rate_bps

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "samplingRateBps": sampling_rate_bps,
            }
        )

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
        sampling_rate_bps = d.pop("samplingRateBps")

        eval_sampling_is_the_automatic_eval_rate_in_basis_points_10000100 = cls(
            sampling_rate_bps=sampling_rate_bps,
        )

        eval_sampling_is_the_automatic_eval_rate_in_basis_points_10000100.additional_properties = d
        return eval_sampling_is_the_automatic_eval_rate_in_basis_points_10000100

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
