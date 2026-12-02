from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.clickhouse_activity_query import ClickhouseActivityQuery
    from ..models.clickhouse_replica_status_says_whether_one_server_of_the_snapshot_answered_the_read_of_its_queries import (
        ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries,
    )
    from ..models.db_error_is_the_error_the_database_returned_instead_of_a_result import (
        DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult,
    )


T = TypeVar("T", bound="ClickhouseActivitySnapshot")


@_attrs_define
class ClickhouseActivitySnapshot:
    """ClickhouseActivitySnapshot is the queries running at one moment on a server, or on every replica of a cluster, read
    from system.processes, or the error the database returned instead. With db_error, it holds nothing else.

        Attributes:
            cluster_name (str | Unset): The cluster whose replicas were read. Absent when only the server the integration
                connects to was.
            collected_at (datetime.datetime | Unset): When the read started, by the clock of the server the integration
                connects to. Set unless db_error is.
            db_error (DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult | Unset):
            queries (list[ClickhouseActivityQuery] | Unset): The executions running, longest first. A list, empty when
                nothing runs, unless db_error is set.
            replicas (list[ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries] | Unset):
                Every server the snapshot covers: each replica the cluster configures, or the one server that answered. A
                replica that did not answer stays listed however many queries were left out.
            truncated (bool | Unset): Queries were left out past the snapshot's row or size bound. Absent when none were.
    """

    cluster_name: str | Unset = UNSET
    collected_at: datetime.datetime | Unset = UNSET
    db_error: DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult | Unset = UNSET
    queries: list[ClickhouseActivityQuery] | Unset = UNSET
    replicas: list[ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_name = self.cluster_name

        collected_at: str | Unset = UNSET
        if not isinstance(self.collected_at, Unset):
            collected_at = self.collected_at.isoformat()

        db_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.db_error, Unset):
            db_error = self.db_error.to_dict()

        queries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.queries, Unset):
            queries = []
            for queries_item_data in self.queries:
                queries_item = queries_item_data.to_dict()
                queries.append(queries_item)

        replicas: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.replicas, Unset):
            replicas = []
            for replicas_item_data in self.replicas:
                replicas_item = replicas_item_data.to_dict()
                replicas.append(replicas_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_name is not UNSET:
            field_dict["cluster_name"] = cluster_name
        if collected_at is not UNSET:
            field_dict["collected_at"] = collected_at
        if db_error is not UNSET:
            field_dict["db_error"] = db_error
        if queries is not UNSET:
            field_dict["queries"] = queries
        if replicas is not UNSET:
            field_dict["replicas"] = replicas
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clickhouse_activity_query import ClickhouseActivityQuery
        from ..models.clickhouse_replica_status_says_whether_one_server_of_the_snapshot_answered_the_read_of_its_queries import (
            ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries,
        )
        from ..models.db_error_is_the_error_the_database_returned_instead_of_a_result import (
            DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult,
        )

        d = dict(src_dict)
        cluster_name = d.pop("cluster_name", UNSET)

        _collected_at = d.pop("collected_at", UNSET)
        collected_at: datetime.datetime | Unset
        if isinstance(_collected_at, Unset) or _collected_at is None:
            collected_at = UNSET
        else:
            collected_at = parse_datetime(_collected_at)

        _db_error = d.pop("db_error", UNSET)
        db_error: DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult | Unset
        if isinstance(_db_error, Unset) or _db_error is None:
            db_error = UNSET
        else:
            db_error = DBErrorIsTheErrorTheDatabaseReturnedInsteadOfAResult.from_dict(_db_error)

        _queries = d.pop("queries", UNSET)
        queries: list[ClickhouseActivityQuery] | Unset = UNSET
        if _queries is not UNSET:
            queries = []
            for queries_item_data in _queries:
                queries_item = ClickhouseActivityQuery.from_dict(queries_item_data)

                queries.append(queries_item)

        _replicas = d.pop("replicas", UNSET)
        replicas: list[ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries] | Unset = (
            UNSET
        )
        if _replicas is not UNSET:
            replicas = []
            for replicas_item_data in _replicas:
                replicas_item = (
                    ClickhouseReplicaStatusSaysWhetherOneServerOfTheSnapshotAnsweredTheReadOfItsQueries.from_dict(
                        replicas_item_data
                    )
                )

                replicas.append(replicas_item)

        truncated = d.pop("truncated", UNSET)

        clickhouse_activity_snapshot = cls(
            cluster_name=cluster_name,
            collected_at=collected_at,
            db_error=db_error,
            queries=queries,
            replicas=replicas,
            truncated=truncated,
        )

        clickhouse_activity_snapshot.additional_properties = d
        return clickhouse_activity_snapshot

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
