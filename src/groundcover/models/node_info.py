from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address import Address
    from ..models.controlled_by import ControlledBy
    from ..models.k8s_node_condition import K8SNodeCondition
    from ..models.node_info_annotations import NodeInfoAnnotations
    from ..models.node_info_labels import NodeInfoLabels
    from ..models.node_info_pods import NodeInfoPods
    from ..models.taint import Taint
    from ..models.warning import Warning_


T = TypeVar("T", bound="NodeInfo")


@_attrs_define
class NodeInfo:
    """
    Attributes:
        addresses (list[Address] | Unset):
        annotations (NodeInfoAnnotations | Unset):
        cluster (str | Unset):
        conditions (list[K8SNodeCondition] | Unset):
        container_runtime_version (str | Unset):
        controlled_by (list[ControlledBy] | Unset):
        creation_timestamp (datetime.datetime | Unset):
        deletion_timestamp (datetime.datetime | Unset):
        env (str | Unset):
        instance_type (str | Unset):
        is_deleted (bool | Unset):
        kernel_version (str | Unset):
        kubelet_version (str | Unset):
        labels (NodeInfoLabels | Unset):
        name (str | Unset):
        node_resource_version (str | Unset):
        node_uid (str | Unset):
        os (str | Unset):
        os_image (str | Unset):
        pods (NodeInfoPods | Unset):
        status (str | Unset):
        taints (list[Taint] | Unset):
        warnings (list[Warning_] | Unset):
    """

    addresses: list[Address] | Unset = UNSET
    annotations: NodeInfoAnnotations | Unset = UNSET
    cluster: str | Unset = UNSET
    conditions: list[K8SNodeCondition] | Unset = UNSET
    container_runtime_version: str | Unset = UNSET
    controlled_by: list[ControlledBy] | Unset = UNSET
    creation_timestamp: datetime.datetime | Unset = UNSET
    deletion_timestamp: datetime.datetime | Unset = UNSET
    env: str | Unset = UNSET
    instance_type: str | Unset = UNSET
    is_deleted: bool | Unset = UNSET
    kernel_version: str | Unset = UNSET
    kubelet_version: str | Unset = UNSET
    labels: NodeInfoLabels | Unset = UNSET
    name: str | Unset = UNSET
    node_resource_version: str | Unset = UNSET
    node_uid: str | Unset = UNSET
    os: str | Unset = UNSET
    os_image: str | Unset = UNSET
    pods: NodeInfoPods | Unset = UNSET
    status: str | Unset = UNSET
    taints: list[Taint] | Unset = UNSET
    warnings: list[Warning_] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        addresses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.addresses, Unset):
            addresses = []
            for addresses_item_data in self.addresses:
                addresses_item = addresses_item_data.to_dict()
                addresses.append(addresses_item)

        annotations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.annotations, Unset):
            annotations = self.annotations.to_dict()

        cluster = self.cluster

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        container_runtime_version = self.container_runtime_version

        controlled_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.controlled_by, Unset):
            controlled_by = []
            for controlled_by_item_data in self.controlled_by:
                controlled_by_item = controlled_by_item_data.to_dict()
                controlled_by.append(controlled_by_item)

        creation_timestamp: str | Unset = UNSET
        if not isinstance(self.creation_timestamp, Unset):
            creation_timestamp = self.creation_timestamp.isoformat()

        deletion_timestamp: str | Unset = UNSET
        if not isinstance(self.deletion_timestamp, Unset):
            deletion_timestamp = self.deletion_timestamp.isoformat()

        env = self.env

        instance_type = self.instance_type

        is_deleted = self.is_deleted

        kernel_version = self.kernel_version

        kubelet_version = self.kubelet_version

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        name = self.name

        node_resource_version = self.node_resource_version

        node_uid = self.node_uid

        os = self.os

        os_image = self.os_image

        pods: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pods, Unset):
            pods = self.pods.to_dict()

        status = self.status

        taints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.taints, Unset):
            taints = []
            for taints_item_data in self.taints:
                taints_item = taints_item_data.to_dict()
                taints.append(taints_item)

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if addresses is not UNSET:
            field_dict["addresses"] = addresses
        if annotations is not UNSET:
            field_dict["annotations"] = annotations
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if container_runtime_version is not UNSET:
            field_dict["containerRuntimeVersion"] = container_runtime_version
        if controlled_by is not UNSET:
            field_dict["controlledBy"] = controlled_by
        if creation_timestamp is not UNSET:
            field_dict["creationTimestamp"] = creation_timestamp
        if deletion_timestamp is not UNSET:
            field_dict["deletionTimestamp"] = deletion_timestamp
        if env is not UNSET:
            field_dict["env"] = env
        if instance_type is not UNSET:
            field_dict["instanceType"] = instance_type
        if is_deleted is not UNSET:
            field_dict["isDeleted"] = is_deleted
        if kernel_version is not UNSET:
            field_dict["kernelVersion"] = kernel_version
        if kubelet_version is not UNSET:
            field_dict["kubeletVersion"] = kubelet_version
        if labels is not UNSET:
            field_dict["labels"] = labels
        if name is not UNSET:
            field_dict["name"] = name
        if node_resource_version is not UNSET:
            field_dict["nodeResourceVersion"] = node_resource_version
        if node_uid is not UNSET:
            field_dict["nodeUID"] = node_uid
        if os is not UNSET:
            field_dict["os"] = os
        if os_image is not UNSET:
            field_dict["osImage"] = os_image
        if pods is not UNSET:
            field_dict["pods"] = pods
        if status is not UNSET:
            field_dict["status"] = status
        if taints is not UNSET:
            field_dict["taints"] = taints
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address import Address
        from ..models.controlled_by import ControlledBy
        from ..models.k8s_node_condition import K8SNodeCondition
        from ..models.node_info_annotations import NodeInfoAnnotations
        from ..models.node_info_labels import NodeInfoLabels
        from ..models.node_info_pods import NodeInfoPods
        from ..models.taint import Taint
        from ..models.warning import Warning_

        d = dict(src_dict)
        _addresses = d.pop("addresses", UNSET)
        addresses: list[Address] | Unset = UNSET
        if _addresses is not UNSET:
            addresses = []
            for addresses_item_data in _addresses:
                addresses_item = Address.from_dict(addresses_item_data)

                addresses.append(addresses_item)

        _annotations = d.pop("annotations", UNSET)
        annotations: NodeInfoAnnotations | Unset
        if isinstance(_annotations, Unset) or _annotations is None:
            annotations = UNSET
        else:
            annotations = NodeInfoAnnotations.from_dict(_annotations)

        cluster = d.pop("cluster", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[K8SNodeCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = K8SNodeCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        container_runtime_version = d.pop("containerRuntimeVersion", UNSET)

        _controlled_by = d.pop("controlledBy", UNSET)
        controlled_by: list[ControlledBy] | Unset = UNSET
        if _controlled_by is not UNSET:
            controlled_by = []
            for controlled_by_item_data in _controlled_by:
                controlled_by_item = ControlledBy.from_dict(controlled_by_item_data)

                controlled_by.append(controlled_by_item)

        _creation_timestamp = d.pop("creationTimestamp", UNSET)
        creation_timestamp: datetime.datetime | Unset
        if isinstance(_creation_timestamp, Unset) or _creation_timestamp is None:
            creation_timestamp = UNSET
        else:
            creation_timestamp = parse_datetime(_creation_timestamp)

        _deletion_timestamp = d.pop("deletionTimestamp", UNSET)
        deletion_timestamp: datetime.datetime | Unset
        if isinstance(_deletion_timestamp, Unset) or _deletion_timestamp is None:
            deletion_timestamp = UNSET
        else:
            deletion_timestamp = parse_datetime(_deletion_timestamp)

        env = d.pop("env", UNSET)

        instance_type = d.pop("instanceType", UNSET)

        is_deleted = d.pop("isDeleted", UNSET)

        kernel_version = d.pop("kernelVersion", UNSET)

        kubelet_version = d.pop("kubeletVersion", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: NodeInfoLabels | Unset
        if isinstance(_labels, Unset) or _labels is None:
            labels = UNSET
        else:
            labels = NodeInfoLabels.from_dict(_labels)

        name = d.pop("name", UNSET)

        node_resource_version = d.pop("nodeResourceVersion", UNSET)

        node_uid = d.pop("nodeUID", UNSET)

        os = d.pop("os", UNSET)

        os_image = d.pop("osImage", UNSET)

        _pods = d.pop("pods", UNSET)
        pods: NodeInfoPods | Unset
        if isinstance(_pods, Unset) or _pods is None:
            pods = UNSET
        else:
            pods = NodeInfoPods.from_dict(_pods)

        status = d.pop("status", UNSET)

        _taints = d.pop("taints", UNSET)
        taints: list[Taint] | Unset = UNSET
        if _taints is not UNSET:
            taints = []
            for taints_item_data in _taints:
                taints_item = Taint.from_dict(taints_item_data)

                taints.append(taints_item)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[Warning_] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = Warning_.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        node_info = cls(
            addresses=addresses,
            annotations=annotations,
            cluster=cluster,
            conditions=conditions,
            container_runtime_version=container_runtime_version,
            controlled_by=controlled_by,
            creation_timestamp=creation_timestamp,
            deletion_timestamp=deletion_timestamp,
            env=env,
            instance_type=instance_type,
            is_deleted=is_deleted,
            kernel_version=kernel_version,
            kubelet_version=kubelet_version,
            labels=labels,
            name=name,
            node_resource_version=node_resource_version,
            node_uid=node_uid,
            os=os,
            os_image=os_image,
            pods=pods,
            status=status,
            taints=taints,
            warnings=warnings,
        )

        node_info.additional_properties = d
        return node_info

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
