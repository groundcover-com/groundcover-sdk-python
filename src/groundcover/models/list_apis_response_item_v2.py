from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_entity import ApiEntity


T = TypeVar("T", bound="ListApisResponseItemV2")


@_attrs_define
class ListApisResponseItemV2:
    """
    Attributes:
        clients (list[ApiEntity] | Unset):
        cluster (str | Unset):
        env (str | Unset):
        error_rate (float | Unset):
        id (str | Unset):
        is_cross_az (bool | Unset):
        is_encrypted (bool | Unset):
        is_external (bool | Unset):
        is_pii (bool | Unset):
        p50 (float | Unset):
        p95 (float | Unset):
        request_rate (float | Unset):
        resource_id (str | Unset):
        resource_name (str | Unset):
        resource_type (str | Unset):
        server (ApiEntity | Unset):
        sub_type (str | Unset):
    """

    clients: list[ApiEntity] | Unset = UNSET
    cluster: str | Unset = UNSET
    env: str | Unset = UNSET
    error_rate: float | Unset = UNSET
    id: str | Unset = UNSET
    is_cross_az: bool | Unset = UNSET
    is_encrypted: bool | Unset = UNSET
    is_external: bool | Unset = UNSET
    is_pii: bool | Unset = UNSET
    p50: float | Unset = UNSET
    p95: float | Unset = UNSET
    request_rate: float | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    server: ApiEntity | Unset = UNSET
    sub_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clients: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.clients, Unset):
            clients = []
            for clients_item_data in self.clients:
                clients_item = clients_item_data.to_dict()
                clients.append(clients_item)

        cluster = self.cluster

        env = self.env

        error_rate = self.error_rate

        id = self.id

        is_cross_az = self.is_cross_az

        is_encrypted = self.is_encrypted

        is_external = self.is_external

        is_pii = self.is_pii

        p50 = self.p50

        p95 = self.p95

        request_rate = self.request_rate

        resource_id = self.resource_id

        resource_name = self.resource_name

        resource_type = self.resource_type

        server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.server, Unset):
            server = self.server.to_dict()

        sub_type = self.sub_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clients is not UNSET:
            field_dict["clients"] = clients
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if env is not UNSET:
            field_dict["env"] = env
        if error_rate is not UNSET:
            field_dict["errorRate"] = error_rate
        if id is not UNSET:
            field_dict["id"] = id
        if is_cross_az is not UNSET:
            field_dict["isCrossAz"] = is_cross_az
        if is_encrypted is not UNSET:
            field_dict["isEncrypted"] = is_encrypted
        if is_external is not UNSET:
            field_dict["isExternal"] = is_external
        if is_pii is not UNSET:
            field_dict["isPii"] = is_pii
        if p50 is not UNSET:
            field_dict["p50"] = p50
        if p95 is not UNSET:
            field_dict["p95"] = p95
        if request_rate is not UNSET:
            field_dict["requestRate"] = request_rate
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if resource_name is not UNSET:
            field_dict["resourceName"] = resource_name
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if server is not UNSET:
            field_dict["server"] = server
        if sub_type is not UNSET:
            field_dict["subType"] = sub_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_entity import ApiEntity

        d = dict(src_dict)
        _clients = d.pop("clients", UNSET)
        clients: list[ApiEntity] | Unset = UNSET
        if _clients is not UNSET:
            clients = []
            for clients_item_data in _clients:
                clients_item = ApiEntity.from_dict(clients_item_data)

                clients.append(clients_item)

        cluster = d.pop("cluster", UNSET)

        env = d.pop("env", UNSET)

        error_rate = d.pop("errorRate", UNSET)

        id = d.pop("id", UNSET)

        is_cross_az = d.pop("isCrossAz", UNSET)

        is_encrypted = d.pop("isEncrypted", UNSET)

        is_external = d.pop("isExternal", UNSET)

        is_pii = d.pop("isPii", UNSET)

        p50 = d.pop("p50", UNSET)

        p95 = d.pop("p95", UNSET)

        request_rate = d.pop("requestRate", UNSET)

        resource_id = d.pop("resourceId", UNSET)

        resource_name = d.pop("resourceName", UNSET)

        resource_type = d.pop("resourceType", UNSET)

        _server = d.pop("server", UNSET)
        server: ApiEntity | Unset
        if isinstance(_server, Unset) or _server is None:
            server = UNSET
        else:
            server = ApiEntity.from_dict(_server)

        sub_type = d.pop("subType", UNSET)

        list_apis_response_item_v2 = cls(
            clients=clients,
            cluster=cluster,
            env=env,
            error_rate=error_rate,
            id=id,
            is_cross_az=is_cross_az,
            is_encrypted=is_encrypted,
            is_external=is_external,
            is_pii=is_pii,
            p50=p50,
            p95=p95,
            request_rate=request_rate,
            resource_id=resource_id,
            resource_name=resource_name,
            resource_type=resource_type,
            server=server,
            sub_type=sub_type,
        )

        list_apis_response_item_v2.additional_properties = d
        return list_apis_response_item_v2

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
