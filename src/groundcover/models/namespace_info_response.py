from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.namespace_info_response_pods import NamespaceInfoResponsePods


T = TypeVar("T", bound="NamespaceInfoResponse")


@_attrs_define
class NamespaceInfoResponse:
    """
    Attributes:
        cluster (str | Unset):
        cpu_usage (float | Unset):
        env (str | Unset):
        is_default (bool | Unset):
        is_system_namespace (bool | Unset):
        issue_count (int | Unset):
        memory_usage (float | Unset):
        name (str | Unset):
        pods (NamespaceInfoResponsePods | Unset):
    """

    cluster: str | Unset = UNSET
    cpu_usage: float | Unset = UNSET
    env: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    is_system_namespace: bool | Unset = UNSET
    issue_count: int | Unset = UNSET
    memory_usage: float | Unset = UNSET
    name: str | Unset = UNSET
    pods: NamespaceInfoResponsePods | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        cpu_usage = self.cpu_usage

        env = self.env

        is_default = self.is_default

        is_system_namespace = self.is_system_namespace

        issue_count = self.issue_count

        memory_usage = self.memory_usage

        name = self.name

        pods: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pods, Unset):
            pods = self.pods.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if cpu_usage is not UNSET:
            field_dict["cpuUsage"] = cpu_usage
        if env is not UNSET:
            field_dict["env"] = env
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if is_system_namespace is not UNSET:
            field_dict["isSystemNamespace"] = is_system_namespace
        if issue_count is not UNSET:
            field_dict["issueCount"] = issue_count
        if memory_usage is not UNSET:
            field_dict["memoryUsage"] = memory_usage
        if name is not UNSET:
            field_dict["name"] = name
        if pods is not UNSET:
            field_dict["pods"] = pods

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.namespace_info_response_pods import NamespaceInfoResponsePods

        d = dict(src_dict)
        cluster = d.pop("cluster", UNSET)

        cpu_usage = d.pop("cpuUsage", UNSET)

        env = d.pop("env", UNSET)

        is_default = d.pop("isDefault", UNSET)

        is_system_namespace = d.pop("isSystemNamespace", UNSET)

        issue_count = d.pop("issueCount", UNSET)

        memory_usage = d.pop("memoryUsage", UNSET)

        name = d.pop("name", UNSET)

        _pods = d.pop("pods", UNSET)
        pods: NamespaceInfoResponsePods | Unset
        if isinstance(_pods, Unset) or _pods is None:
            pods = UNSET
        else:
            pods = NamespaceInfoResponsePods.from_dict(_pods)

        namespace_info_response = cls(
            cluster=cluster,
            cpu_usage=cpu_usage,
            env=env,
            is_default=is_default,
            is_system_namespace=is_system_namespace,
            issue_count=issue_count,
            memory_usage=memory_usage,
            name=name,
            pods=pods,
        )

        namespace_info_response.additional_properties = d
        return namespace_info_response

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
