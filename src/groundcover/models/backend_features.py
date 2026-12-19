from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="BackendFeatures")


@_attrs_define
class BackendFeatures:
    """
    Attributes:
        allow_ai_features (bool | Unset):
        allow_coding_agent_integrations (bool | Unset):
        allow_linear_connector (bool | Unset):
        effective_ai_features_enabled (bool | Unset):
        effective_semantic_intelligence_enabled (bool | Unset): EffectiveSemanticIntelligenceEnabled is true only on a
            backend that advertises the
            semantic-intelligence feature, with AI allowed and not opted out and the Semantic Intelligence switch on.
        investigations_enabled (bool | Unset): InvestigationsEnabled is the organization's Investigations setting, set
            only on a backend that runs
            investigations with AI effectively enabled.
    """

    allow_ai_features: bool | Unset = UNSET
    allow_coding_agent_integrations: bool | Unset = UNSET
    allow_linear_connector: bool | Unset = UNSET
    effective_ai_features_enabled: bool | Unset = UNSET
    effective_semantic_intelligence_enabled: bool | Unset = UNSET
    investigations_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_ai_features = self.allow_ai_features

        allow_coding_agent_integrations = self.allow_coding_agent_integrations

        allow_linear_connector = self.allow_linear_connector

        effective_ai_features_enabled = self.effective_ai_features_enabled

        effective_semantic_intelligence_enabled = self.effective_semantic_intelligence_enabled

        investigations_enabled = self.investigations_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allow_ai_features is not UNSET:
            field_dict["allowAIFeatures"] = allow_ai_features
        if allow_coding_agent_integrations is not UNSET:
            field_dict["allowCodingAgentIntegrations"] = allow_coding_agent_integrations
        if allow_linear_connector is not UNSET:
            field_dict["allowLinearConnector"] = allow_linear_connector
        if effective_ai_features_enabled is not UNSET:
            field_dict["effectiveAIFeaturesEnabled"] = effective_ai_features_enabled
        if effective_semantic_intelligence_enabled is not UNSET:
            field_dict["effectiveSemanticIntelligenceEnabled"] = effective_semantic_intelligence_enabled
        if investigations_enabled is not UNSET:
            field_dict["investigationsEnabled"] = investigations_enabled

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
        allow_ai_features = d.pop("allowAIFeatures", UNSET)

        allow_coding_agent_integrations = d.pop("allowCodingAgentIntegrations", UNSET)

        allow_linear_connector = d.pop("allowLinearConnector", UNSET)

        effective_ai_features_enabled = d.pop("effectiveAIFeaturesEnabled", UNSET)

        effective_semantic_intelligence_enabled = d.pop("effectiveSemanticIntelligenceEnabled", UNSET)

        investigations_enabled = d.pop("investigationsEnabled", UNSET)

        backend_features = cls(
            allow_ai_features=allow_ai_features,
            allow_coding_agent_integrations=allow_coding_agent_integrations,
            allow_linear_connector=allow_linear_connector,
            effective_ai_features_enabled=effective_ai_features_enabled,
            effective_semantic_intelligence_enabled=effective_semantic_intelligence_enabled,
            investigations_enabled=investigations_enabled,
        )

        backend_features.additional_properties = d
        return backend_features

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
