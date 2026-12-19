from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.json_string import JSONString


T = TypeVar("T", bound="GetContainerInfoResponse")


@_attrs_define
class GetContainerInfoResponse:
    """
    Attributes:
        commit_hash (str | Unset):
        container_env (JSONString | Unset):
        container_image (str | Unset):
        container_name (str | Unset):
        container_started_at (str | Unset):
        namespace (str | Unset):
        node_name (str | Unset):
        owner_kind (str | Unset):
        pod_name (str | Unset):
        repository_url (str | Unset):
        resource_version (str | Unset):
        uid (str | Unset):
    """

    commit_hash: str | Unset = UNSET
    container_env: JSONString | Unset = UNSET
    container_image: str | Unset = UNSET
    container_name: str | Unset = UNSET
    container_started_at: str | Unset = UNSET
    namespace: str | Unset = UNSET
    node_name: str | Unset = UNSET
    owner_kind: str | Unset = UNSET
    pod_name: str | Unset = UNSET
    repository_url: str | Unset = UNSET
    resource_version: str | Unset = UNSET
    uid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        commit_hash = self.commit_hash

        container_env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.container_env, Unset):
            container_env = self.container_env.to_dict()

        container_image = self.container_image

        container_name = self.container_name

        container_started_at = self.container_started_at

        namespace = self.namespace

        node_name = self.node_name

        owner_kind = self.owner_kind

        pod_name = self.pod_name

        repository_url = self.repository_url

        resource_version = self.resource_version

        uid = self.uid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if commit_hash is not UNSET:
            field_dict["commitHash"] = commit_hash
        if container_env is not UNSET:
            field_dict["containerEnv"] = container_env
        if container_image is not UNSET:
            field_dict["containerImage"] = container_image
        if container_name is not UNSET:
            field_dict["containerName"] = container_name
        if container_started_at is not UNSET:
            field_dict["containerStartedAt"] = container_started_at
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if node_name is not UNSET:
            field_dict["nodeName"] = node_name
        if owner_kind is not UNSET:
            field_dict["ownerKind"] = owner_kind
        if pod_name is not UNSET:
            field_dict["podName"] = pod_name
        if repository_url is not UNSET:
            field_dict["repositoryUrl"] = repository_url
        if resource_version is not UNSET:
            field_dict["resourceVersion"] = resource_version
        if uid is not UNSET:
            field_dict["uid"] = uid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.json_string import JSONString

        d = dict(src_dict)
        commit_hash = d.pop("commitHash", UNSET)

        _container_env = d.pop("containerEnv", UNSET)
        container_env: JSONString | Unset
        if isinstance(_container_env, Unset) or _container_env is None:
            container_env = UNSET
        else:
            container_env = JSONString.from_dict(_container_env)

        container_image = d.pop("containerImage", UNSET)

        container_name = d.pop("containerName", UNSET)

        container_started_at = d.pop("containerStartedAt", UNSET)

        namespace = d.pop("namespace", UNSET)

        node_name = d.pop("nodeName", UNSET)

        owner_kind = d.pop("ownerKind", UNSET)

        pod_name = d.pop("podName", UNSET)

        repository_url = d.pop("repositoryUrl", UNSET)

        resource_version = d.pop("resourceVersion", UNSET)

        uid = d.pop("uid", UNSET)

        get_container_info_response = cls(
            commit_hash=commit_hash,
            container_env=container_env,
            container_image=container_image,
            container_name=container_name,
            container_started_at=container_started_at,
            namespace=namespace,
            node_name=node_name,
            owner_kind=owner_kind,
            pod_name=pod_name,
            repository_url=repository_url,
            resource_version=resource_version,
            uid=uid,
        )

        get_container_info_response.additional_properties = d
        return get_container_info_response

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
