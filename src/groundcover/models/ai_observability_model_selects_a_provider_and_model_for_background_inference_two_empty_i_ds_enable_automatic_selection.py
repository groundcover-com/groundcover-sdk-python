from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar(
    "T", bound="AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection"
)


@_attrs_define
class AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection:
    """
    Attributes:
        model_id (str):
        provider_id (str):
    """

    model_id: str
    provider_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_id = self.model_id

        provider_id = self.provider_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "modelId": model_id,
                "providerId": provider_id,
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
        model_id = d.pop("modelId")

        provider_id = d.pop("providerId")

        ai_observability_model_selects_a_provider_and_model_for_background_inference_two_empty_i_ds_enable_automatic_selection = cls(
            model_id=model_id,
            provider_id=provider_id,
        )

        ai_observability_model_selects_a_provider_and_model_for_background_inference_two_empty_i_ds_enable_automatic_selection.additional_properties = d
        return ai_observability_model_selects_a_provider_and_model_for_background_inference_two_empty_i_ds_enable_automatic_selection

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
