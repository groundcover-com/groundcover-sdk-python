from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_observability_model_selects_a_provider_and_model_for_background_inference_two_empty_i_ds_enable_automatic_selection import (
        AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection,
    )
    from ..models.ai_observability_sampling_controls_new_conversations_in_basis_points_10000100 import (
        AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100,
    )


T = TypeVar("T", bound="TenantAISettingsResponse")


@_attrs_define
class TenantAISettingsResponse:
    """
    Attributes:
        ai_observability_model
            (AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection | Unset):
        ai_observability_sampling (AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100 | Unset):
        allow_ai_features (bool | Unset):
        backend_name (str | Unset):
        customer_ai_features_opt_out (bool | Unset):
        effective_ai_features_enabled (bool | Unset):
        semantic_intelligence_enabled (bool | Unset): The stored Semantic Intelligence switch. Whether Goals are served
            also needs the backend's
            semantic-intelligence feature; backend/list reports effectiveSemanticIntelligenceEnabled.
    """

    ai_observability_model: (
        AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection | Unset
    ) = UNSET
    ai_observability_sampling: AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100 | Unset = UNSET
    allow_ai_features: bool | Unset = UNSET
    backend_name: str | Unset = UNSET
    customer_ai_features_opt_out: bool | Unset = UNSET
    effective_ai_features_enabled: bool | Unset = UNSET
    semantic_intelligence_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ai_observability_model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai_observability_model, Unset):
            ai_observability_model = self.ai_observability_model.to_dict()

        ai_observability_sampling: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai_observability_sampling, Unset):
            ai_observability_sampling = self.ai_observability_sampling.to_dict()

        allow_ai_features = self.allow_ai_features

        backend_name = self.backend_name

        customer_ai_features_opt_out = self.customer_ai_features_opt_out

        effective_ai_features_enabled = self.effective_ai_features_enabled

        semantic_intelligence_enabled = self.semantic_intelligence_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ai_observability_model is not UNSET:
            field_dict["aiObservabilityModel"] = ai_observability_model
        if ai_observability_sampling is not UNSET:
            field_dict["aiObservabilitySampling"] = ai_observability_sampling
        if allow_ai_features is not UNSET:
            field_dict["allowAIFeatures"] = allow_ai_features
        if backend_name is not UNSET:
            field_dict["backendName"] = backend_name
        if customer_ai_features_opt_out is not UNSET:
            field_dict["customerAIFeaturesOptOut"] = customer_ai_features_opt_out
        if effective_ai_features_enabled is not UNSET:
            field_dict["effectiveAIFeaturesEnabled"] = effective_ai_features_enabled
        if semantic_intelligence_enabled is not UNSET:
            field_dict["semanticIntelligenceEnabled"] = semantic_intelligence_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_observability_model_selects_a_provider_and_model_for_background_inference_two_empty_i_ds_enable_automatic_selection import (
            AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection,
        )
        from ..models.ai_observability_sampling_controls_new_conversations_in_basis_points_10000100 import (
            AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100,
        )

        d = dict(src_dict)
        _ai_observability_model = d.pop("aiObservabilityModel", UNSET)
        ai_observability_model: (
            AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection
            | Unset
        )
        if isinstance(_ai_observability_model, Unset) or _ai_observability_model is None:
            ai_observability_model = UNSET
        else:
            ai_observability_model = AIObservabilityModelSelectsAProviderAndModelForBackgroundInferenceTwoEmptyIDsEnableAutomaticSelection.from_dict(
                _ai_observability_model
            )

        _ai_observability_sampling = d.pop("aiObservabilitySampling", UNSET)
        ai_observability_sampling: AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100 | Unset
        if isinstance(_ai_observability_sampling, Unset) or _ai_observability_sampling is None:
            ai_observability_sampling = UNSET
        else:
            ai_observability_sampling = AIObservabilitySamplingControlsNewConversationsInBasisPoints10000100.from_dict(
                _ai_observability_sampling
            )

        allow_ai_features = d.pop("allowAIFeatures", UNSET)

        backend_name = d.pop("backendName", UNSET)

        customer_ai_features_opt_out = d.pop("customerAIFeaturesOptOut", UNSET)

        effective_ai_features_enabled = d.pop("effectiveAIFeaturesEnabled", UNSET)

        semantic_intelligence_enabled = d.pop("semanticIntelligenceEnabled", UNSET)

        tenant_ai_settings_response = cls(
            ai_observability_model=ai_observability_model,
            ai_observability_sampling=ai_observability_sampling,
            allow_ai_features=allow_ai_features,
            backend_name=backend_name,
            customer_ai_features_opt_out=customer_ai_features_opt_out,
            effective_ai_features_enabled=effective_ai_features_enabled,
            semantic_intelligence_enabled=semantic_intelligence_enabled,
        )

        tenant_ai_settings_response.additional_properties = d
        return tenant_ai_settings_response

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
