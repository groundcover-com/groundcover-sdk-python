from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.clickhouse_activity_query_profile_events import ClickhouseActivityQueryProfileEvents
    from ..models.clickhouse_activity_query_settings import ClickhouseActivityQuerySettings


T = TypeVar("T", bound="ClickhouseActivityQuery")


@_attrs_define
class ClickhouseActivityQuery:
    """ClickhouseActivityQuery is one execution of a query on one server, a row of its system.processes. A distributed
    query has one for the initial query and one for each child a replica runs for it.

        Attributes:
            client_address (str): The address of the client that sent the initial query.
            client_name (str):
            database (str):
            elapsed_seconds (float):
            host (str): The server running this execution, as it names itself: hostName().
            initial_query_id (str): ClickHouse's initial_query_id: the run_id of the query the client sent. A child
                execution carries its initial
                query's.
            initial_user (str): The user of the initial query.
            is_cancelled (bool):
            is_initial_query (bool): False for a child a replica runs for another server's query.
            memory_bytes (int):
            native_query_id (str): ClickHouse's normalized_query_hash in decimal, as DB Query Stats keeps it: the same for
                every run of the query's
                shape, its literals aside.
            peak_memory_bytes (int):
            peak_threads_usage (int):
            port (int): The server's native TCP port.
            profile_events (ClickhouseActivityQueryProfileEvents): The execution's counters so far, of
                OSCPUVirtualTimeMicroseconds, OSCPUWaitMicroseconds, OSIOWaitMicroseconds,
                MemoryOvercommitWaitTimeMicroseconds, OSReadBytes and OSWriteBytes. A counter still at zero is absent.
            query_kind (str): Such as Select or Insert.
            read_bytes (int):
            read_rows (int): Read so far by this execution. An initial query's counters can already include its children's,
                so the
                executions of one query do not add up.
            run_id (str): This execution across snapshots while it runs: ClickHouse's query_id. A server refuses a second
                running query
                with the same ID, but a client-chosen ID can come back once its query ends, and only the server enforces it, so
                a run is host, port and run_id.
            settings (ClickhouseActivityQuerySettings): The values of max_threads, max_memory_usage, max_execution_time,
                max_bytes_before_external_group_by and
                max_bytes_before_external_sort. A setting left at the server's default is absent.
            total_rows_approx (int): ClickHouse's estimate of the rows the execution will read; it can change as the query
                runs.
            user (str):
            written_bytes (int):
            written_rows (int):
            log_comment (str | Unset): The query's log_comment setting, cut at 1024 characters. Absent when the query set
                none; empty when it set an
                empty one.
            query_text (str | Unset): The query as ClickHouse shows it, cut at 5120 characters. Only when the request asked
                for it.
    """

    client_address: str
    client_name: str
    database: str
    elapsed_seconds: float
    host: str
    initial_query_id: str
    initial_user: str
    is_cancelled: bool
    is_initial_query: bool
    memory_bytes: int
    native_query_id: str
    peak_memory_bytes: int
    peak_threads_usage: int
    port: int
    profile_events: ClickhouseActivityQueryProfileEvents
    query_kind: str
    read_bytes: int
    read_rows: int
    run_id: str
    settings: ClickhouseActivityQuerySettings
    total_rows_approx: int
    user: str
    written_bytes: int
    written_rows: int
    log_comment: str | Unset = UNSET
    query_text: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_address = self.client_address

        client_name = self.client_name

        database = self.database

        elapsed_seconds = self.elapsed_seconds

        host = self.host

        initial_query_id = self.initial_query_id

        initial_user = self.initial_user

        is_cancelled = self.is_cancelled

        is_initial_query = self.is_initial_query

        memory_bytes = self.memory_bytes

        native_query_id = self.native_query_id

        peak_memory_bytes = self.peak_memory_bytes

        peak_threads_usage = self.peak_threads_usage

        port = self.port

        profile_events = self.profile_events.to_dict()

        query_kind = self.query_kind

        read_bytes = self.read_bytes

        read_rows = self.read_rows

        run_id = self.run_id

        settings = self.settings.to_dict()

        total_rows_approx = self.total_rows_approx

        user = self.user

        written_bytes = self.written_bytes

        written_rows = self.written_rows

        log_comment = self.log_comment

        query_text = self.query_text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_address": client_address,
                "client_name": client_name,
                "database": database,
                "elapsed_seconds": elapsed_seconds,
                "host": host,
                "initial_query_id": initial_query_id,
                "initial_user": initial_user,
                "is_cancelled": is_cancelled,
                "is_initial_query": is_initial_query,
                "memory_bytes": memory_bytes,
                "native_query_id": native_query_id,
                "peak_memory_bytes": peak_memory_bytes,
                "peak_threads_usage": peak_threads_usage,
                "port": port,
                "profile_events": profile_events,
                "query_kind": query_kind,
                "read_bytes": read_bytes,
                "read_rows": read_rows,
                "run_id": run_id,
                "settings": settings,
                "total_rows_approx": total_rows_approx,
                "user": user,
                "written_bytes": written_bytes,
                "written_rows": written_rows,
            }
        )
        if log_comment is not UNSET:
            field_dict["log_comment"] = log_comment
        if query_text is not UNSET:
            field_dict["query_text"] = query_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clickhouse_activity_query_profile_events import ClickhouseActivityQueryProfileEvents
        from ..models.clickhouse_activity_query_settings import ClickhouseActivityQuerySettings

        d = dict(src_dict)
        client_address = d.pop("client_address")

        client_name = d.pop("client_name")

        database = d.pop("database")

        elapsed_seconds = d.pop("elapsed_seconds")

        host = d.pop("host")

        initial_query_id = d.pop("initial_query_id")

        initial_user = d.pop("initial_user")

        is_cancelled = d.pop("is_cancelled")

        is_initial_query = d.pop("is_initial_query")

        memory_bytes = d.pop("memory_bytes")

        native_query_id = d.pop("native_query_id")

        peak_memory_bytes = d.pop("peak_memory_bytes")

        peak_threads_usage = d.pop("peak_threads_usage")

        port = d.pop("port")

        profile_events = ClickhouseActivityQueryProfileEvents.from_dict(d.pop("profile_events"))

        query_kind = d.pop("query_kind")

        read_bytes = d.pop("read_bytes")

        read_rows = d.pop("read_rows")

        run_id = d.pop("run_id")

        settings = ClickhouseActivityQuerySettings.from_dict(d.pop("settings"))

        total_rows_approx = d.pop("total_rows_approx")

        user = d.pop("user")

        written_bytes = d.pop("written_bytes")

        written_rows = d.pop("written_rows")

        log_comment = d.pop("log_comment", UNSET)

        query_text = d.pop("query_text", UNSET)

        clickhouse_activity_query = cls(
            client_address=client_address,
            client_name=client_name,
            database=database,
            elapsed_seconds=elapsed_seconds,
            host=host,
            initial_query_id=initial_query_id,
            initial_user=initial_user,
            is_cancelled=is_cancelled,
            is_initial_query=is_initial_query,
            memory_bytes=memory_bytes,
            native_query_id=native_query_id,
            peak_memory_bytes=peak_memory_bytes,
            peak_threads_usage=peak_threads_usage,
            port=port,
            profile_events=profile_events,
            query_kind=query_kind,
            read_bytes=read_bytes,
            read_rows=read_rows,
            run_id=run_id,
            settings=settings,
            total_rows_approx=total_rows_approx,
            user=user,
            written_bytes=written_bytes,
            written_rows=written_rows,
            log_comment=log_comment,
            query_text=query_text,
        )

        clickhouse_activity_query.additional_properties = d
        return clickhouse_activity_query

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
