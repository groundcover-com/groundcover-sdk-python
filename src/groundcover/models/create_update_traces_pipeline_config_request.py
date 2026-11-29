from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="CreateUpdateTracesPipelineConfigRequest")


@_attrs_define
class CreateUpdateTracesPipelineConfigRequest:
    """CreateOrUpdateTracesPipelineConfigRequest defines the request structure for creating or updating a traces pipeline
    configuration

        Attributes:
            base_uuid (str | Unset): The uuid of the version this save was made from. When set, the save is refused with 409
                PIPELINE_CONFIG_CONFLICT if the pipeline has been saved since.
            value (str | Unset):
    """

    base_uuid: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_uuid = self.base_uuid

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if base_uuid is not UNSET:
            field_dict["base_uuid"] = base_uuid
        if value is not UNSET:
            field_dict["value"] = value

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
        base_uuid = d.pop("base_uuid", UNSET)

        value = d.pop("value", UNSET)

        create_update_traces_pipeline_config_request = cls(
            base_uuid=base_uuid,
            value=value,
        )

        create_update_traces_pipeline_config_request.additional_properties = d
        return create_update_traces_pipeline_config_request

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
