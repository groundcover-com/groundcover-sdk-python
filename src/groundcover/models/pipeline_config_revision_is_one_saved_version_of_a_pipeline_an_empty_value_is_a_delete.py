from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="PipelineConfigRevisionIsOneSavedVersionOfAPipelineAnEmptyValueIsADelete")


@_attrs_define
class PipelineConfigRevisionIsOneSavedVersionOfAPipelineAnEmptyValueIsADelete:
    """
    Attributes:
        created_by (str | Unset):
        created_timestamp (datetime.datetime | Unset):
        revision_number (int | Unset): Counts the pipeline's saved versions from 1, oldest first.
        uuid (str | Unset):
        value (str | Unset):
    """

    created_by: str | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    revision_number: int | Unset = UNSET
    uuid: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by = self.created_by

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        revision_number = self.revision_number

        uuid = self.uuid

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_timestamp is not UNSET:
            field_dict["created_timestamp"] = created_timestamp
        if revision_number is not UNSET:
            field_dict["revision_number"] = revision_number
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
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
        created_by = d.pop("created_by", UNSET)

        _created_timestamp = d.pop("created_timestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset) or _created_timestamp is None:
            created_timestamp = UNSET
        else:
            created_timestamp = parse_datetime(_created_timestamp)

        revision_number = d.pop("revision_number", UNSET)

        uuid = d.pop("uuid", UNSET)

        value = d.pop("value", UNSET)

        pipeline_config_revision_is_one_saved_version_of_a_pipeline_an_empty_value_is_a_delete = cls(
            created_by=created_by,
            created_timestamp=created_timestamp,
            revision_number=revision_number,
            uuid=uuid,
            value=value,
        )

        pipeline_config_revision_is_one_saved_version_of_a_pipeline_an_empty_value_is_a_delete.additional_properties = d
        return pipeline_config_revision_is_one_saved_version_of_a_pipeline_an_empty_value_is_a_delete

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
