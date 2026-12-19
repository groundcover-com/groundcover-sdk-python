from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backend_features import BackendFeatures
    from ..models.properties import Properties
    from ..models.search_settings_are_one_backends_search_behavior_options import (
        SearchSettingsAreOneBackendsSearchBehaviorOptions,
    )


T = TypeVar("T", bound="BackendInfo")


@_attrs_define
class BackendInfo:
    """
    Attributes:
        backend_id (str | Unset):
        backend_name (str | Unset):
        backend_properties (Properties | Unset):
        cloud (str | Unset): Cloud is the cloud provider the backend runs on (e.g. AWS, GCP), set only for an online
            backend
            that has reported its settings.
        config (BackendFeatures | Unset):
        deployment_version (str | Unset):
        features (list[str] | Unset): Features is the portal-advertised feature list
        in_cloud (bool | Unset):
        licensed (bool | Unset):
        name (str | Unset):
        online (bool | Unset):
        search_settings (SearchSettingsAreOneBackendsSearchBehaviorOptions | Unset):
        status (str | Unset):
    """

    backend_id: str | Unset = UNSET
    backend_name: str | Unset = UNSET
    backend_properties: Properties | Unset = UNSET
    cloud: str | Unset = UNSET
    config: BackendFeatures | Unset = UNSET
    deployment_version: str | Unset = UNSET
    features: list[str] | Unset = UNSET
    in_cloud: bool | Unset = UNSET
    licensed: bool | Unset = UNSET
    name: str | Unset = UNSET
    online: bool | Unset = UNSET
    search_settings: SearchSettingsAreOneBackendsSearchBehaviorOptions | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backend_id = self.backend_id

        backend_name = self.backend_name

        backend_properties: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backend_properties, Unset):
            backend_properties = self.backend_properties.to_dict()

        cloud = self.cloud

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        deployment_version = self.deployment_version

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        in_cloud = self.in_cloud

        licensed = self.licensed

        name = self.name

        online = self.online

        search_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_settings, Unset):
            search_settings = self.search_settings.to_dict()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backend_id is not UNSET:
            field_dict["backendId"] = backend_id
        if backend_name is not UNSET:
            field_dict["backendName"] = backend_name
        if backend_properties is not UNSET:
            field_dict["backendProperties"] = backend_properties
        if cloud is not UNSET:
            field_dict["cloud"] = cloud
        if config is not UNSET:
            field_dict["config"] = config
        if deployment_version is not UNSET:
            field_dict["deploymentVersion"] = deployment_version
        if features is not UNSET:
            field_dict["features"] = features
        if in_cloud is not UNSET:
            field_dict["inCloud"] = in_cloud
        if licensed is not UNSET:
            field_dict["licensed"] = licensed
        if name is not UNSET:
            field_dict["name"] = name
        if online is not UNSET:
            field_dict["online"] = online
        if search_settings is not UNSET:
            field_dict["searchSettings"] = search_settings
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.backend_features import BackendFeatures
        from ..models.properties import Properties
        from ..models.search_settings_are_one_backends_search_behavior_options import (
            SearchSettingsAreOneBackendsSearchBehaviorOptions,
        )

        d = dict(src_dict)
        backend_id = d.pop("backendId", UNSET)

        backend_name = d.pop("backendName", UNSET)

        _backend_properties = d.pop("backendProperties", UNSET)
        backend_properties: Properties | Unset
        if isinstance(_backend_properties, Unset) or _backend_properties is None:
            backend_properties = UNSET
        else:
            backend_properties = Properties.from_dict(_backend_properties)

        cloud = d.pop("cloud", UNSET)

        _config = d.pop("config", UNSET)
        config: BackendFeatures | Unset
        if isinstance(_config, Unset) or _config is None:
            config = UNSET
        else:
            config = BackendFeatures.from_dict(_config)

        deployment_version = d.pop("deploymentVersion", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        in_cloud = d.pop("inCloud", UNSET)

        licensed = d.pop("licensed", UNSET)

        name = d.pop("name", UNSET)

        online = d.pop("online", UNSET)

        _search_settings = d.pop("searchSettings", UNSET)
        search_settings: SearchSettingsAreOneBackendsSearchBehaviorOptions | Unset
        if isinstance(_search_settings, Unset) or _search_settings is None:
            search_settings = UNSET
        else:
            search_settings = SearchSettingsAreOneBackendsSearchBehaviorOptions.from_dict(_search_settings)

        status = d.pop("status", UNSET)

        backend_info = cls(
            backend_id=backend_id,
            backend_name=backend_name,
            backend_properties=backend_properties,
            cloud=cloud,
            config=config,
            deployment_version=deployment_version,
            features=features,
            in_cloud=in_cloud,
            licensed=licensed,
            name=name,
            online=online,
            search_settings=search_settings,
            status=status,
        )

        backend_info.additional_properties = d
        return backend_info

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
