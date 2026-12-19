from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.k8s_object_condition import K8SObjectCondition
    from ..models.pod_container_info import PodContainerInfo
    from ..models.toleration import Toleration


T = TypeVar("T", bound="PodInfoResponse")


@_attrs_define
class PodInfoResponse:
    """
    Attributes:
        annotations (list[str] | Unset):
        cluster (str | Unset):
        conditions (list[K8SObjectCondition] | Unset):
        containers (list[PodContainerInfo] | Unset):
        creation_time (datetime.datetime | Unset):
        env (str | Unset):
        init_containers (list[PodContainerInfo] | Unset):
        labels (list[str] | Unset):
        name (str | Unset):
        namespace (str | Unset):
        node (str | Unset):
        owner (str | Unset):
        pod_ip (str | Unset):
        pod_ips (list[str] | Unset):
        qos_class (str | Unset):
        resource_version (str | Unset):
        restarts (int | Unset):
        service_account (str | Unset):
        status (str | Unset):
        tolerations (list[Toleration] | Unset):
        uid (str | Unset):
        workload (str | Unset):
    """

    annotations: list[str] | Unset = UNSET
    cluster: str | Unset = UNSET
    conditions: list[K8SObjectCondition] | Unset = UNSET
    containers: list[PodContainerInfo] | Unset = UNSET
    creation_time: datetime.datetime | Unset = UNSET
    env: str | Unset = UNSET
    init_containers: list[PodContainerInfo] | Unset = UNSET
    labels: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    namespace: str | Unset = UNSET
    node: str | Unset = UNSET
    owner: str | Unset = UNSET
    pod_ip: str | Unset = UNSET
    pod_ips: list[str] | Unset = UNSET
    qos_class: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    restarts: int | Unset = UNSET
    service_account: str | Unset = UNSET
    status: str | Unset = UNSET
    tolerations: list[Toleration] | Unset = UNSET
    uid: str | Unset = UNSET
    workload: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        annotations: list[str] | Unset = UNSET
        if not isinstance(self.annotations, Unset):
            annotations = self.annotations

        cluster = self.cluster

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        containers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.containers, Unset):
            containers = []
            for containers_item_data in self.containers:
                containers_item = containers_item_data.to_dict()
                containers.append(containers_item)

        creation_time: str | Unset = UNSET
        if not isinstance(self.creation_time, Unset):
            creation_time = self.creation_time.isoformat()

        env = self.env

        init_containers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.init_containers, Unset):
            init_containers = []
            for init_containers_item_data in self.init_containers:
                init_containers_item = init_containers_item_data.to_dict()
                init_containers.append(init_containers_item)

        labels: list[str] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels

        name = self.name

        namespace = self.namespace

        node = self.node

        owner = self.owner

        pod_ip = self.pod_ip

        pod_ips: list[str] | Unset = UNSET
        if not isinstance(self.pod_ips, Unset):
            pod_ips = self.pod_ips

        qos_class = self.qos_class

        resource_version = self.resource_version

        restarts = self.restarts

        service_account = self.service_account

        status = self.status

        tolerations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tolerations, Unset):
            tolerations = []
            for tolerations_item_data in self.tolerations:
                tolerations_item = tolerations_item_data.to_dict()
                tolerations.append(tolerations_item)

        uid = self.uid

        workload = self.workload

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if annotations is not UNSET:
            field_dict["annotations"] = annotations
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if containers is not UNSET:
            field_dict["containers"] = containers
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if env is not UNSET:
            field_dict["env"] = env
        if init_containers is not UNSET:
            field_dict["initContainers"] = init_containers
        if labels is not UNSET:
            field_dict["labels"] = labels
        if name is not UNSET:
            field_dict["name"] = name
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if node is not UNSET:
            field_dict["node"] = node
        if owner is not UNSET:
            field_dict["owner"] = owner
        if pod_ip is not UNSET:
            field_dict["podIp"] = pod_ip
        if pod_ips is not UNSET:
            field_dict["podIps"] = pod_ips
        if qos_class is not UNSET:
            field_dict["qosClass"] = qos_class
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if restarts is not UNSET:
            field_dict["restarts"] = restarts
        if service_account is not UNSET:
            field_dict["serviceAccount"] = service_account
        if status is not UNSET:
            field_dict["status"] = status
        if tolerations is not UNSET:
            field_dict["tolerations"] = tolerations
        if uid is not UNSET:
            field_dict["uid"] = uid
        if workload is not UNSET:
            field_dict["workload"] = workload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.k8s_object_condition import K8SObjectCondition
        from ..models.pod_container_info import PodContainerInfo
        from ..models.toleration import Toleration

        d = dict(src_dict)
        annotations = cast(list[str], d.pop("annotations", UNSET))

        cluster = d.pop("cluster", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[K8SObjectCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = K8SObjectCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        _containers = d.pop("containers", UNSET)
        containers: list[PodContainerInfo] | Unset = UNSET
        if _containers is not UNSET:
            containers = []
            for containers_item_data in _containers:
                containers_item = PodContainerInfo.from_dict(containers_item_data)

                containers.append(containers_item)

        _creation_time = d.pop("creationTime", UNSET)
        creation_time: datetime.datetime | Unset
        if isinstance(_creation_time, Unset) or _creation_time is None:
            creation_time = UNSET
        else:
            creation_time = parse_datetime(_creation_time)

        env = d.pop("env", UNSET)

        _init_containers = d.pop("initContainers", UNSET)
        init_containers: list[PodContainerInfo] | Unset = UNSET
        if _init_containers is not UNSET:
            init_containers = []
            for init_containers_item_data in _init_containers:
                init_containers_item = PodContainerInfo.from_dict(init_containers_item_data)

                init_containers.append(init_containers_item)

        labels = cast(list[str], d.pop("labels", UNSET))

        name = d.pop("name", UNSET)

        namespace = d.pop("namespace", UNSET)

        node = d.pop("node", UNSET)

        owner = d.pop("owner", UNSET)

        pod_ip = d.pop("podIp", UNSET)

        pod_ips = cast(list[str], d.pop("podIps", UNSET))

        qos_class = d.pop("qosClass", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        restarts = d.pop("restarts", UNSET)

        service_account = d.pop("serviceAccount", UNSET)

        status = d.pop("status", UNSET)

        _tolerations = d.pop("tolerations", UNSET)
        tolerations: list[Toleration] | Unset = UNSET
        if _tolerations is not UNSET:
            tolerations = []
            for tolerations_item_data in _tolerations:
                tolerations_item = Toleration.from_dict(tolerations_item_data)

                tolerations.append(tolerations_item)

        uid = d.pop("uid", UNSET)

        workload = d.pop("workload", UNSET)

        pod_info_response = cls(
            annotations=annotations,
            cluster=cluster,
            conditions=conditions,
            containers=containers,
            creation_time=creation_time,
            env=env,
            init_containers=init_containers,
            labels=labels,
            name=name,
            namespace=namespace,
            node=node,
            owner=owner,
            pod_ip=pod_ip,
            pod_ips=pod_ips,
            qos_class=qos_class,
            resource_version=resource_version,
            restarts=restarts,
            service_account=service_account,
            status=status,
            tolerations=tolerations,
            uid=uid,
            workload=workload,
        )

        pod_info_response.additional_properties = d
        return pod_info_response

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
