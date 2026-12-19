from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_entity import ApiEntity
    from ..models.messaging_api_entity import MessagingApiEntity


T = TypeVar("T", bound="MessagingApisResponseItem")


@_attrs_define
class MessagingApisResponseItem:
    """
    Attributes:
        clients (list[MessagingApiEntity] | Unset):
        cluster (str | Unset):
        env (str | Unset):
        error_rate (float | Unset):
        id (str | Unset):
        is_cross_az (bool | Unset):
        is_encrypted (bool | Unset):
        is_external (bool | Unset):
        is_pii (bool | Unset):
        lag_p50 (float | Unset):
        lag_p95 (float | Unset):
        lagged_messages (int | Unset):
        p50 (float | Unset):
        p95 (float | Unset):
        partitions (int | Unset):
        request_rate (float | Unset):
        resource_ids (list[str] | Unset):
        resource_name (str | Unset):
        resource_type (str | Unset):
        server (ApiEntity | Unset):
    """

    clients: list[MessagingApiEntity] | Unset = UNSET
    cluster: str | Unset = UNSET
    env: str | Unset = UNSET
    error_rate: float | Unset = UNSET
    id: str | Unset = UNSET
    is_cross_az: bool | Unset = UNSET
    is_encrypted: bool | Unset = UNSET
    is_external: bool | Unset = UNSET
    is_pii: bool | Unset = UNSET
    lag_p50: float | Unset = UNSET
    lag_p95: float | Unset = UNSET
    lagged_messages: int | Unset = UNSET
    p50: float | Unset = UNSET
    p95: float | Unset = UNSET
    partitions: int | Unset = UNSET
    request_rate: float | Unset = UNSET
    resource_ids: list[str] | Unset = UNSET
    resource_name: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    server: ApiEntity | Unset = UNSET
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

        lag_p50 = self.lag_p50

        lag_p95 = self.lag_p95

        lagged_messages = self.lagged_messages

        p50 = self.p50

        p95 = self.p95

        partitions = self.partitions

        request_rate = self.request_rate

        resource_ids: list[str] | Unset = UNSET
        if not isinstance(self.resource_ids, Unset):
            resource_ids = self.resource_ids

        resource_name = self.resource_name

        resource_type = self.resource_type

        server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.server, Unset):
            server = self.server.to_dict()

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
        if lag_p50 is not UNSET:
            field_dict["lagP50"] = lag_p50
        if lag_p95 is not UNSET:
            field_dict["lagP95"] = lag_p95
        if lagged_messages is not UNSET:
            field_dict["laggedMessages"] = lagged_messages
        if p50 is not UNSET:
            field_dict["p50"] = p50
        if p95 is not UNSET:
            field_dict["p95"] = p95
        if partitions is not UNSET:
            field_dict["partitions"] = partitions
        if request_rate is not UNSET:
            field_dict["requestRate"] = request_rate
        if resource_ids is not UNSET:
            field_dict["resourceIds"] = resource_ids
        if resource_name is not UNSET:
            field_dict["resourceName"] = resource_name
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if server is not UNSET:
            field_dict["server"] = server

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_entity import ApiEntity
        from ..models.messaging_api_entity import MessagingApiEntity

        d = dict(src_dict)
        _clients = d.pop("clients", UNSET)
        clients: list[MessagingApiEntity] | Unset = UNSET
        if _clients is not UNSET:
            clients = []
            for clients_item_data in _clients:
                clients_item = MessagingApiEntity.from_dict(clients_item_data)

                clients.append(clients_item)

        cluster = d.pop("cluster", UNSET)

        env = d.pop("env", UNSET)

        error_rate = d.pop("errorRate", UNSET)

        id = d.pop("id", UNSET)

        is_cross_az = d.pop("isCrossAz", UNSET)

        is_encrypted = d.pop("isEncrypted", UNSET)

        is_external = d.pop("isExternal", UNSET)

        is_pii = d.pop("isPii", UNSET)

        lag_p50 = d.pop("lagP50", UNSET)

        lag_p95 = d.pop("lagP95", UNSET)

        lagged_messages = d.pop("laggedMessages", UNSET)

        p50 = d.pop("p50", UNSET)

        p95 = d.pop("p95", UNSET)

        partitions = d.pop("partitions", UNSET)

        request_rate = d.pop("requestRate", UNSET)

        resource_ids = cast(list[str], d.pop("resourceIds", UNSET))

        resource_name = d.pop("resourceName", UNSET)

        resource_type = d.pop("resourceType", UNSET)

        _server = d.pop("server", UNSET)
        server: ApiEntity | Unset
        if isinstance(_server, Unset) or _server is None:
            server = UNSET
        else:
            server = ApiEntity.from_dict(_server)

        messaging_apis_response_item = cls(
            clients=clients,
            cluster=cluster,
            env=env,
            error_rate=error_rate,
            id=id,
            is_cross_az=is_cross_az,
            is_encrypted=is_encrypted,
            is_external=is_external,
            is_pii=is_pii,
            lag_p50=lag_p50,
            lag_p95=lag_p95,
            lagged_messages=lagged_messages,
            p50=p50,
            p95=p95,
            partitions=partitions,
            request_rate=request_rate,
            resource_ids=resource_ids,
            resource_name=resource_name,
            resource_type=resource_type,
            server=server,
        )

        messaging_apis_response_item.additional_properties = d
        return messaging_apis_response_item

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
