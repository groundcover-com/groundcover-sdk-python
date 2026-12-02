from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries")


@_attrs_define
class ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries:
    """
    Attributes:
        host (str): A server that answered is named as its queries name it, by hostName(). One that did not is named by
            the
            address the cluster configures for it.
        port (int):
        responded (bool): False for a replica the read could not reach: the snapshot holds none of its queries.
    """

    host: str
    port: int
    responded: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        port = self.port

        responded = self.responded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "port": port,
                "responded": responded,
            }
        )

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
        host = d.pop("host")

        port = d.pop("port")

        responded = d.pop("responded")

        clickhouse_replica_status_says_whether_one_server_of_the_snapshot_answered_the_read_of_its_queries = cls(
            host=host,
            port=port,
            responded=responded,
        )

        clickhouse_replica_status_says_whether_one_server_of_the_snapshot_answered_the_read_of_its_queries.additional_properties = d
        return clickhouse_replica_status_says_whether_one_server_of_the_snapshot_answered_the_read_of_its_queries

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
