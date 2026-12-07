from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mysql_activity_session_query_text_kind import MysqlActivitySessionQueryTextKind
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="MysqlActivitySession")


@_attrs_define
class MysqlActivitySession:
    """MysqlActivitySession is one client thread of performance_schema.threads, with its InnoDB transaction from
    information_schema.INNODB_TRX. Null fields are null there; the trx fields are null outside a transaction.

        Attributes:
            processlist_id (int): The connection ID, as SHOW PROCESSLIST and KILL name it. MySQL counts it up, so it names
                one session until
                the server restarts.
            run_id (str): One session lifetime across snapshots: a UUID derived from the server instance, its start time and
                processlist_id, as each instance counts its connections from one after every restart.
            thread_id (int):
            blocked_by (list[int] | Unset): The processlist IDs that hold an InnoDB row lock or a metadata lock this session
                waits for. Empty when it
                waits for none, or only for a background thread, which has no ID. Absent on every session of a lock storm:
                past 10000 waits of either kind the lists would be incomplete.
            client_address (None | str | Unset): The client's address, or its host name where MySQL resolved one:
                skip_name_resolve turns that off.
            command (None | str | Unset): Such as Query, Execute or Sleep.
            database (None | str | Unset):
            native_query_id (None | str | Unset): The statement digest, as DB Query Stats keeps it. Null with the
                statements_digest consumer off.
            query_text (str | Unset): The statement as the server shows it, literals included, cut at 5120 characters and at
                the server's
                performance_schema_max_sql_text_length. Only when the request asked for it.
            query_text_kind (MysqlActivitySessionQueryTextKind | Unset): current: the statement the thread runs. last: the
                last statement of a sleeping thread; on an idle blocker it
                need not be the one that took the lock.
            state (None | str | Unset): What the thread is doing, such as updating or Waiting for table metadata lock.
            time_seconds (int | None | Unset): Seconds the thread has been in its current state.
            trx_id (None | str | Unset):
            trx_rows_locked (int | None | Unset):
            trx_rows_modified (int | None | Unset): What a rollback would have to undo.
            trx_started (datetime.datetime | None | Unset):
            trx_state (None | str | Unset): RUNNING, LOCK WAIT, ROLLING BACK or COMMITTING.
            trx_wait_started (datetime.datetime | None | Unset): When the transaction's current lock wait began.
            user (None | str | Unset):
    """

    processlist_id: int
    run_id: str
    thread_id: int
    blocked_by: list[int] | Unset = UNSET
    client_address: None | str | Unset = UNSET
    command: None | str | Unset = UNSET
    database: None | str | Unset = UNSET
    native_query_id: None | str | Unset = UNSET
    query_text: str | Unset = UNSET
    query_text_kind: MysqlActivitySessionQueryTextKind | Unset = UNSET
    state: None | str | Unset = UNSET
    time_seconds: int | None | Unset = UNSET
    trx_id: None | str | Unset = UNSET
    trx_rows_locked: int | None | Unset = UNSET
    trx_rows_modified: int | None | Unset = UNSET
    trx_started: datetime.datetime | None | Unset = UNSET
    trx_state: None | str | Unset = UNSET
    trx_wait_started: datetime.datetime | None | Unset = UNSET
    user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        processlist_id = self.processlist_id

        run_id = self.run_id

        thread_id = self.thread_id

        blocked_by: list[int] | Unset = UNSET
        if not isinstance(self.blocked_by, Unset):
            blocked_by = self.blocked_by

        client_address: None | str | Unset
        if isinstance(self.client_address, Unset):
            client_address = UNSET
        else:
            client_address = self.client_address

        command: None | str | Unset
        if isinstance(self.command, Unset):
            command = UNSET
        else:
            command = self.command

        database: None | str | Unset
        if isinstance(self.database, Unset):
            database = UNSET
        else:
            database = self.database

        native_query_id: None | str | Unset
        if isinstance(self.native_query_id, Unset):
            native_query_id = UNSET
        else:
            native_query_id = self.native_query_id

        query_text = self.query_text

        query_text_kind: str | Unset = UNSET
        if not isinstance(self.query_text_kind, Unset):
            query_text_kind = self.query_text_kind.value

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        time_seconds: int | None | Unset
        if isinstance(self.time_seconds, Unset):
            time_seconds = UNSET
        else:
            time_seconds = self.time_seconds

        trx_id: None | str | Unset
        if isinstance(self.trx_id, Unset):
            trx_id = UNSET
        else:
            trx_id = self.trx_id

        trx_rows_locked: int | None | Unset
        if isinstance(self.trx_rows_locked, Unset):
            trx_rows_locked = UNSET
        else:
            trx_rows_locked = self.trx_rows_locked

        trx_rows_modified: int | None | Unset
        if isinstance(self.trx_rows_modified, Unset):
            trx_rows_modified = UNSET
        else:
            trx_rows_modified = self.trx_rows_modified

        trx_started: None | str | Unset
        if isinstance(self.trx_started, Unset):
            trx_started = UNSET
        elif isinstance(self.trx_started, datetime.datetime):
            trx_started = self.trx_started.isoformat()
        else:
            trx_started = self.trx_started

        trx_state: None | str | Unset
        if isinstance(self.trx_state, Unset):
            trx_state = UNSET
        else:
            trx_state = self.trx_state

        trx_wait_started: None | str | Unset
        if isinstance(self.trx_wait_started, Unset):
            trx_wait_started = UNSET
        elif isinstance(self.trx_wait_started, datetime.datetime):
            trx_wait_started = self.trx_wait_started.isoformat()
        else:
            trx_wait_started = self.trx_wait_started

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "processlist_id": processlist_id,
                "run_id": run_id,
                "thread_id": thread_id,
            }
        )
        if blocked_by is not UNSET:
            field_dict["blocked_by"] = blocked_by
        if client_address is not UNSET:
            field_dict["client_address"] = client_address
        if command is not UNSET:
            field_dict["command"] = command
        if database is not UNSET:
            field_dict["database"] = database
        if native_query_id is not UNSET:
            field_dict["native_query_id"] = native_query_id
        if query_text is not UNSET:
            field_dict["query_text"] = query_text
        if query_text_kind is not UNSET:
            field_dict["query_text_kind"] = query_text_kind
        if state is not UNSET:
            field_dict["state"] = state
        if time_seconds is not UNSET:
            field_dict["time_seconds"] = time_seconds
        if trx_id is not UNSET:
            field_dict["trx_id"] = trx_id
        if trx_rows_locked is not UNSET:
            field_dict["trx_rows_locked"] = trx_rows_locked
        if trx_rows_modified is not UNSET:
            field_dict["trx_rows_modified"] = trx_rows_modified
        if trx_started is not UNSET:
            field_dict["trx_started"] = trx_started
        if trx_state is not UNSET:
            field_dict["trx_state"] = trx_state
        if trx_wait_started is not UNSET:
            field_dict["trx_wait_started"] = trx_wait_started
        if user is not UNSET:
            field_dict["user"] = user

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
        processlist_id = d.pop("processlist_id")

        run_id = d.pop("run_id")

        thread_id = d.pop("thread_id")

        blocked_by = cast(list[int], d.pop("blocked_by", UNSET))

        def _parse_client_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_address = _parse_client_address(d.pop("client_address", UNSET))

        def _parse_command(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        command = _parse_command(d.pop("command", UNSET))

        def _parse_database(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        database = _parse_database(d.pop("database", UNSET))

        def _parse_native_query_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        native_query_id = _parse_native_query_id(d.pop("native_query_id", UNSET))

        query_text = d.pop("query_text", UNSET)

        _query_text_kind = d.pop("query_text_kind", UNSET)
        query_text_kind: MysqlActivitySessionQueryTextKind | Unset
        if isinstance(_query_text_kind, Unset) or _query_text_kind is None:
            query_text_kind = UNSET
        else:
            query_text_kind = MysqlActivitySessionQueryTextKind(_query_text_kind)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_time_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time_seconds = _parse_time_seconds(d.pop("time_seconds", UNSET))

        def _parse_trx_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trx_id = _parse_trx_id(d.pop("trx_id", UNSET))

        def _parse_trx_rows_locked(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trx_rows_locked = _parse_trx_rows_locked(d.pop("trx_rows_locked", UNSET))

        def _parse_trx_rows_modified(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trx_rows_modified = _parse_trx_rows_modified(d.pop("trx_rows_modified", UNSET))

        def _parse_trx_started(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trx_started_type_0 = datetime.datetime.fromisoformat(data)

                return trx_started_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        trx_started = _parse_trx_started(d.pop("trx_started", UNSET))

        def _parse_trx_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trx_state = _parse_trx_state(d.pop("trx_state", UNSET))

        def _parse_trx_wait_started(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trx_wait_started_type_0 = datetime.datetime.fromisoformat(data)

                return trx_wait_started_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        trx_wait_started = _parse_trx_wait_started(d.pop("trx_wait_started", UNSET))

        def _parse_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        mysql_activity_session = cls(
            processlist_id=processlist_id,
            run_id=run_id,
            thread_id=thread_id,
            blocked_by=blocked_by,
            client_address=client_address,
            command=command,
            database=database,
            native_query_id=native_query_id,
            query_text=query_text,
            query_text_kind=query_text_kind,
            state=state,
            time_seconds=time_seconds,
            trx_id=trx_id,
            trx_rows_locked=trx_rows_locked,
            trx_rows_modified=trx_rows_modified,
            trx_started=trx_started,
            trx_state=trx_state,
            trx_wait_started=trx_wait_started,
            user=user,
        )

        mysql_activity_session.additional_properties = d
        return mysql_activity_session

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
