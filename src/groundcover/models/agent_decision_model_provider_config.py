from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_decision_model_provider_config_provider import AgentDecisionModelProviderConfigProvider

T = TypeVar("T", bound="AgentDecisionModelProviderConfig")


@_attrs_define
class AgentDecisionModelProviderConfig:
    """
    Attributes:
        enabled (bool):
        is_secret_ref_set (bool):
        provider (AgentDecisionModelProviderConfigProvider): Null until a provider is configured.
        version (int):
    """

    enabled: bool
    is_secret_ref_set: bool
    provider: AgentDecisionModelProviderConfigProvider
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        is_secret_ref_set = self.is_secret_ref_set

        provider = self.provider.value

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "isSecretRefSet": is_secret_ref_set,
                "provider": provider,
                "version": version,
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
        enabled = d.pop("enabled")

        is_secret_ref_set = d.pop("isSecretRefSet")

        provider = AgentDecisionModelProviderConfigProvider(d.pop("provider"))

        version = d.pop("version")

        agent_decision_model_provider_config = cls(
            enabled=enabled,
            is_secret_ref_set=is_secret_ref_set,
            provider=provider,
            version=version,
        )

        agent_decision_model_provider_config.additional_properties = d
        return agent_decision_model_provider_config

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
