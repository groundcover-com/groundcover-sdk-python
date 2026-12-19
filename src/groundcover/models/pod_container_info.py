from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mount import Mount


T = TypeVar("T", bound="PodContainerInfo")


@_attrs_define
class PodContainerInfo:
    """
    Attributes:
        mounts (list[Mount] | Unset):
        env (list[str] | Unset):
        image (str | Unset):
        image_pull_policy (str | Unset):
        name (str | Unset):
        ports (list[str] | Unset):
        started (bool | Unset):
        status (str | Unset):
    """

    mounts: list[Mount] | Unset = UNSET
    env: list[str] | Unset = UNSET
    image: str | Unset = UNSET
    image_pull_policy: str | Unset = UNSET
    name: str | Unset = UNSET
    ports: list[str] | Unset = UNSET
    started: bool | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mounts, Unset):
            mounts = []
            for mounts_item_data in self.mounts:
                mounts_item = mounts_item_data.to_dict()
                mounts.append(mounts_item)

        env: list[str] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env

        image = self.image

        image_pull_policy = self.image_pull_policy

        name = self.name

        ports: list[str] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        started = self.started

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mounts is not UNSET:
            field_dict["Mounts"] = mounts
        if env is not UNSET:
            field_dict["env"] = env
        if image is not UNSET:
            field_dict["image"] = image
        if image_pull_policy is not UNSET:
            field_dict["imagePullPolicy"] = image_pull_policy
        if name is not UNSET:
            field_dict["name"] = name
        if ports is not UNSET:
            field_dict["ports"] = ports
        if started is not UNSET:
            field_dict["started"] = started
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mount import Mount

        d = dict(src_dict)
        _mounts = d.pop("Mounts", UNSET)
        mounts: list[Mount] | Unset = UNSET
        if _mounts is not UNSET:
            mounts = []
            for mounts_item_data in _mounts:
                mounts_item = Mount.from_dict(mounts_item_data)

                mounts.append(mounts_item)

        env = cast(list[str], d.pop("env", UNSET))

        image = d.pop("image", UNSET)

        image_pull_policy = d.pop("imagePullPolicy", UNSET)

        name = d.pop("name", UNSET)

        ports = cast(list[str], d.pop("ports", UNSET))

        started = d.pop("started", UNSET)

        status = d.pop("status", UNSET)

        pod_container_info = cls(
            mounts=mounts,
            env=env,
            image=image,
            image_pull_policy=image_pull_policy,
            name=name,
            ports=ports,
            started=started,
            status=status,
        )

        pod_container_info.additional_properties = d
        return pod_container_info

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
