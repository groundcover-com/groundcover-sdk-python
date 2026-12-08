from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="ActivityRequestNamesTheDatabaseServerWhoseLiveActivityToCollect")


@_attrs_define
class ActivityRequestNamesTheDatabaseServerWhoseLiveActivityToCollect:
    """
    Attributes:
        cluster (str): The cluster the caller sees the server from, such as the one a query ran in. Of several
            integrations on the
            server, one that runs there is preferred.
        server_address (str): The server's host, as its integration names it.
        env (str | Unset): The env the caller sees the server from. It picks between integrations the cluster does not
            tell apart.
        include_query_text (bool | Unset): Capture the query text of each session or execution, which can hold customer
            data. Without it, none carries text.
        server_port (int | Unset): PostgreSQL: defaults to 5432. MySQL: defaults to 3306. ClickHouse: optional, and only
            picks between two integrations on the server.
    """

    cluster: str
    server_address: str
    env: str | Unset = UNSET
    include_query_text: bool | Unset = UNSET
    server_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster = self.cluster

        server_address = self.server_address

        env = self.env

        include_query_text = self.include_query_text

        server_port = self.server_port

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cluster": cluster,
                "server_address": server_address,
            }
        )
        if env is not UNSET:
            field_dict["env"] = env
        if include_query_text is not UNSET:
            field_dict["include_query_text"] = include_query_text
        if server_port is not UNSET:
            field_dict["server_port"] = server_port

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
        cluster = d.pop("cluster")

        server_address = d.pop("server_address")

        env = d.pop("env", UNSET)

        include_query_text = d.pop("include_query_text", UNSET)

        server_port = d.pop("server_port", UNSET)

        activity_request_names_the_database_server_whose_live_activity_to_collect = cls(
            cluster=cluster,
            server_address=server_address,
            env=env,
            include_query_text=include_query_text,
            server_port=server_port,
        )

        activity_request_names_the_database_server_whose_live_activity_to_collect.additional_properties = d
        return activity_request_names_the_database_server_whose_live_activity_to_collect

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
