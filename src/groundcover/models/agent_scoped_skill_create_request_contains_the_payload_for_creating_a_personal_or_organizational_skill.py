from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill")


@_attrs_define
class AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill:
    """
    Attributes:
        instructions (str):
        name (str):
        when_to_use (str):
        description (None | str | Unset):
        is_provisioned (bool | Unset): Whether this Skill is managed by provisioning.
    """

    instructions: str
    name: str
    when_to_use: str
    description: None | str | Unset = UNSET
    is_provisioned: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instructions = self.instructions

        name = self.name

        when_to_use = self.when_to_use

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_provisioned = self.is_provisioned

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instructions": instructions,
                "name": name,
                "when_to_use": when_to_use,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_provisioned is not UNSET:
            field_dict["is_provisioned"] = is_provisioned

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
        instructions = d.pop("instructions")

        name = d.pop("name")

        when_to_use = d.pop("when_to_use")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_provisioned = d.pop("is_provisioned", UNSET)

        agent_scoped_skill_create_request_contains_the_payload_for_creating_a_personal_or_organizational_skill = cls(
            instructions=instructions,
            name=name,
            when_to_use=when_to_use,
            description=description,
            is_provisioned=is_provisioned,
        )

        agent_scoped_skill_create_request_contains_the_payload_for_creating_a_personal_or_organizational_skill.additional_properties = d
        return agent_scoped_skill_create_request_contains_the_payload_for_creating_a_personal_or_organizational_skill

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
