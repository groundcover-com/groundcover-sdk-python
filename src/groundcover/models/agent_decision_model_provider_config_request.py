from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_decision_model_provider_config_request_provider import (
    AgentDecisionModelProviderConfigRequestProvider,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="AgentDecisionModelProviderConfigRequest")


@_attrs_define
class AgentDecisionModelProviderConfigRequest:
    """
    Attributes:
        enabled (bool): Disabling decision models keeps the saved provider and key.
        expected_version (int): Version returned by GET, including on retries. Zero before the first save.
        provider (AgentDecisionModelProviderConfigRequestProvider | Unset): Required when enabling decision models.
        secret_ref (str | Unset): Fleet Manager key reference required on first enable or provider change.
    """

    enabled: bool
    expected_version: int
    provider: AgentDecisionModelProviderConfigRequestProvider | Unset = UNSET
    secret_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        expected_version = self.expected_version

        provider: str | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider.value

        secret_ref = self.secret_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "expectedVersion": expected_version,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if secret_ref is not UNSET:
            field_dict["secretRef"] = secret_ref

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

        expected_version = d.pop("expectedVersion")

        _provider = d.pop("provider", UNSET)
        provider: AgentDecisionModelProviderConfigRequestProvider | Unset
        if isinstance(_provider, Unset) or _provider is None:
            provider = UNSET
        else:
            provider = AgentDecisionModelProviderConfigRequestProvider(_provider)

        secret_ref = d.pop("secretRef", UNSET)

        agent_decision_model_provider_config_request = cls(
            enabled=enabled,
            expected_version=expected_version,
            provider=provider,
            secret_ref=secret_ref,
        )

        agent_decision_model_provider_config_request.additional_properties = d
        return agent_decision_model_provider_config_request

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
