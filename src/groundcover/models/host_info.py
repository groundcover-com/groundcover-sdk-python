from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.host_info_attributes import HostInfoAttributes
    from ..models.host_info_labels import HostInfoLabels
    from ..models.host_info_metadata import HostInfoMetadata


T = TypeVar("T", bound="HostInfo")


@_attrs_define
class HostInfo:
    """
    Attributes:
        attributes (HostInfoAttributes | Unset):
        cloud_provider (str | Unset):
        cluster (str | Unset):
        env (str | Unset):
        host_name (str | Unset):
        instance_id (str | Unset):
        instance_type (str | Unset):
        labels (HostInfoLabels | Unset):
        last_booted (datetime.datetime | Unset):
        metadata (HostInfoMetadata | Unset):
        name (str | Unset):
        private_ips (list[str] | Unset):
        public_ips (list[str] | Unset):
        region (str | Unset):
    """

    attributes: HostInfoAttributes | Unset = UNSET
    cloud_provider: str | Unset = UNSET
    cluster: str | Unset = UNSET
    env: str | Unset = UNSET
    host_name: str | Unset = UNSET
    instance_id: str | Unset = UNSET
    instance_type: str | Unset = UNSET
    labels: HostInfoLabels | Unset = UNSET
    last_booted: datetime.datetime | Unset = UNSET
    metadata: HostInfoMetadata | Unset = UNSET
    name: str | Unset = UNSET
    private_ips: list[str] | Unset = UNSET
    public_ips: list[str] | Unset = UNSET
    region: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        cloud_provider = self.cloud_provider

        cluster = self.cluster

        env = self.env

        host_name = self.host_name

        instance_id = self.instance_id

        instance_type = self.instance_type

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        last_booted: str | Unset = UNSET
        if not isinstance(self.last_booted, Unset):
            last_booted = self.last_booted.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        name = self.name

        private_ips: list[str] | Unset = UNSET
        if not isinstance(self.private_ips, Unset):
            private_ips = self.private_ips

        public_ips: list[str] | Unset = UNSET
        if not isinstance(self.public_ips, Unset):
            public_ips = self.public_ips

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if env is not UNSET:
            field_dict["env"] = env
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if instance_id is not UNSET:
            field_dict["instanceId"] = instance_id
        if instance_type is not UNSET:
            field_dict["instanceType"] = instance_type
        if labels is not UNSET:
            field_dict["labels"] = labels
        if last_booted is not UNSET:
            field_dict["lastBooted"] = last_booted
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if name is not UNSET:
            field_dict["name"] = name
        if private_ips is not UNSET:
            field_dict["privateIps"] = private_ips
        if public_ips is not UNSET:
            field_dict["publicIps"] = public_ips
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.host_info_attributes import HostInfoAttributes
        from ..models.host_info_labels import HostInfoLabels
        from ..models.host_info_metadata import HostInfoMetadata

        d = dict(src_dict)
        _attributes = d.pop("attributes", UNSET)
        attributes: HostInfoAttributes | Unset
        if isinstance(_attributes, Unset) or _attributes is None:
            attributes = UNSET
        else:
            attributes = HostInfoAttributes.from_dict(_attributes)

        cloud_provider = d.pop("cloudProvider", UNSET)

        cluster = d.pop("cluster", UNSET)

        env = d.pop("env", UNSET)

        host_name = d.pop("hostName", UNSET)

        instance_id = d.pop("instanceId", UNSET)

        instance_type = d.pop("instanceType", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: HostInfoLabels | Unset
        if isinstance(_labels, Unset) or _labels is None:
            labels = UNSET
        else:
            labels = HostInfoLabels.from_dict(_labels)

        _last_booted = d.pop("lastBooted", UNSET)
        last_booted: datetime.datetime | Unset
        if isinstance(_last_booted, Unset) or _last_booted is None:
            last_booted = UNSET
        else:
            last_booted = parse_datetime(_last_booted)

        _metadata = d.pop("metadata", UNSET)
        metadata: HostInfoMetadata | Unset
        if isinstance(_metadata, Unset) or _metadata is None:
            metadata = UNSET
        else:
            metadata = HostInfoMetadata.from_dict(_metadata)

        name = d.pop("name", UNSET)

        private_ips = cast(list[str], d.pop("privateIps", UNSET))

        public_ips = cast(list[str], d.pop("publicIps", UNSET))

        region = d.pop("region", UNSET)

        host_info = cls(
            attributes=attributes,
            cloud_provider=cloud_provider,
            cluster=cluster,
            env=env,
            host_name=host_name,
            instance_id=instance_id,
            instance_type=instance_type,
            labels=labels,
            last_booted=last_booted,
            metadata=metadata,
            name=name,
            private_ips=private_ips,
            public_ips=public_ips,
            region=region,
        )

        host_info.additional_properties = d
        return host_info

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
