from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes")


@_attrs_define
class InstanceIsOnePlaceAndPodThatSentMatchingProfilesPodIsEmptyOutsideKubernetes:
    """
    Attributes:
        cluster (str | Unset):
        env (str | Unset):
        namespace (str | Unset):
        pod (str | Unset):
    """

    cluster: str | Unset = UNSET
    env: str | Unset = UNSET
    namespace: str | Unset = UNSET
    pod: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        env = self.env

        namespace = self.namespace

        pod = self.pod

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if env is not UNSET:
            field_dict["env"] = env
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if pod is not UNSET:
            field_dict["pod"] = pod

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
        cluster = d.pop("cluster", UNSET)

        env = d.pop("env", UNSET)

        namespace = d.pop("namespace", UNSET)

        pod = d.pop("pod", UNSET)

        instance_is_one_place_and_pod_that_sent_matching_profiles_pod_is_empty_outside_kubernetes = cls(
            cluster=cluster,
            env=env,
            namespace=namespace,
            pod=pod,
        )

        instance_is_one_place_and_pod_that_sent_matching_profiles_pod_is_empty_outside_kubernetes.additional_properties = d
        return instance_is_one_place_and_pod_that_sent_matching_profiles_pod_is_empty_outside_kubernetes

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
