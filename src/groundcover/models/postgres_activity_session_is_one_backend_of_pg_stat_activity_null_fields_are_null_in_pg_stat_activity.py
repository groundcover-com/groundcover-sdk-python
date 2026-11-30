from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity_query_text_kind import (
    PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind,
)
from .._generated_types import UNSET, Unset

T = TypeVar("T", bound="PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity")


@_attrs_define
class PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity:
    """
    Attributes:
        pid (int):
        application_name (None | str | Unset):
        backend_start (datetime.datetime | None | Unset):
        blocked_by (list[int] | Unset): The distinct PIDs that directly block this session, including ones without
            details here. Empty when no
            blocker was seen; absent for a lock waiter whose blockers were not looked up.
        client_address (None | str | Unset):
        client_hostname (None | str | Unset): The client's reverse DNS name, which PostgreSQL looks up only with
            log_hostname on.
        database (None | str | Unset):
        database_oid (int | None | Unset):
        native_query_id (None | str | Unset): PostgreSQL's signed 64-bit query_id in decimal, as DB Query Stats keeps
            it. Null before PostgreSQL 14 or
            with compute_query_id off.
        query_start (datetime.datetime | None | Unset):
        query_text (str | Unset): The text PostgreSQL shows, possibly with placeholders, cut at 5120 characters and at
            the server's
            track_activity_query_size. Only when the request asked for it.
        query_text_kind
            (PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind | Unset):
            current: the statement an active session runs. last: the last statement of any other session; on an idle
            blocker it need not be the one that took the lock.
        run_id (None | str | Unset): One session lifetime across snapshots: a UUID derived from pid and backend_start,
            as PostgreSQL reuses PIDs.
            Null without backend_start.
        state (None | str | Unset): Such as active, idle in transaction or idle in transaction (aborted).
        state_change (datetime.datetime | None | Unset):
        user (None | str | Unset):
        user_oid (int | None | Unset):
        wait_event (None | str | Unset):
        wait_event_type (None | str | Unset):
        xact_start (datetime.datetime | None | Unset):
    """

    pid: int
    application_name: None | str | Unset = UNSET
    backend_start: datetime.datetime | None | Unset = UNSET
    blocked_by: list[int] | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_hostname: None | str | Unset = UNSET
    database: None | str | Unset = UNSET
    database_oid: int | None | Unset = UNSET
    native_query_id: None | str | Unset = UNSET
    query_start: datetime.datetime | None | Unset = UNSET
    query_text: str | Unset = UNSET
    query_text_kind: (
        PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind | Unset
    ) = UNSET
    run_id: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    state_change: datetime.datetime | None | Unset = UNSET
    user: None | str | Unset = UNSET
    user_oid: int | None | Unset = UNSET
    wait_event: None | str | Unset = UNSET
    wait_event_type: None | str | Unset = UNSET
    xact_start: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pid = self.pid

        application_name: None | str | Unset
        if isinstance(self.application_name, Unset):
            application_name = UNSET
        else:
            application_name = self.application_name

        backend_start: None | str | Unset
        if isinstance(self.backend_start, Unset):
            backend_start = UNSET
        elif isinstance(self.backend_start, datetime.datetime):
            backend_start = self.backend_start.isoformat()
        else:
            backend_start = self.backend_start

        blocked_by: list[int] | Unset = UNSET
        if not isinstance(self.blocked_by, Unset):
            blocked_by = self.blocked_by

        client_address: None | str | Unset
        if isinstance(self.client_address, Unset):
            client_address = UNSET
        else:
            client_address = self.client_address

        client_hostname: None | str | Unset
        if isinstance(self.client_hostname, Unset):
            client_hostname = UNSET
        else:
            client_hostname = self.client_hostname

        database: None | str | Unset
        if isinstance(self.database, Unset):
            database = UNSET
        else:
            database = self.database

        database_oid: int | None | Unset
        if isinstance(self.database_oid, Unset):
            database_oid = UNSET
        else:
            database_oid = self.database_oid

        native_query_id: None | str | Unset
        if isinstance(self.native_query_id, Unset):
            native_query_id = UNSET
        else:
            native_query_id = self.native_query_id

        query_start: None | str | Unset
        if isinstance(self.query_start, Unset):
            query_start = UNSET
        elif isinstance(self.query_start, datetime.datetime):
            query_start = self.query_start.isoformat()
        else:
            query_start = self.query_start

        query_text = self.query_text

        query_text_kind: str | Unset = UNSET
        if not isinstance(self.query_text_kind, Unset):
            query_text_kind = self.query_text_kind.value

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        else:
            run_id = self.run_id

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        state_change: None | str | Unset
        if isinstance(self.state_change, Unset):
            state_change = UNSET
        elif isinstance(self.state_change, datetime.datetime):
            state_change = self.state_change.isoformat()
        else:
            state_change = self.state_change

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        user_oid: int | None | Unset
        if isinstance(self.user_oid, Unset):
            user_oid = UNSET
        else:
            user_oid = self.user_oid

        wait_event: None | str | Unset
        if isinstance(self.wait_event, Unset):
            wait_event = UNSET
        else:
            wait_event = self.wait_event

        wait_event_type: None | str | Unset
        if isinstance(self.wait_event_type, Unset):
            wait_event_type = UNSET
        else:
            wait_event_type = self.wait_event_type

        xact_start: None | str | Unset
        if isinstance(self.xact_start, Unset):
            xact_start = UNSET
        elif isinstance(self.xact_start, datetime.datetime):
            xact_start = self.xact_start.isoformat()
        else:
            xact_start = self.xact_start

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pid": pid,
            }
        )
        if application_name is not UNSET:
            field_dict["application_name"] = application_name
        if backend_start is not UNSET:
            field_dict["backend_start"] = backend_start
        if blocked_by is not UNSET:
            field_dict["blocked_by"] = blocked_by
        if client_address is not UNSET:
            field_dict["client_address"] = client_address
        if client_hostname is not UNSET:
            field_dict["client_hostname"] = client_hostname
        if database is not UNSET:
            field_dict["database"] = database
        if database_oid is not UNSET:
            field_dict["database_oid"] = database_oid
        if native_query_id is not UNSET:
            field_dict["native_query_id"] = native_query_id
        if query_start is not UNSET:
            field_dict["query_start"] = query_start
        if query_text is not UNSET:
            field_dict["query_text"] = query_text
        if query_text_kind is not UNSET:
            field_dict["query_text_kind"] = query_text_kind
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if state is not UNSET:
            field_dict["state"] = state
        if state_change is not UNSET:
            field_dict["state_change"] = state_change
        if user is not UNSET:
            field_dict["user"] = user
        if user_oid is not UNSET:
            field_dict["user_oid"] = user_oid
        if wait_event is not UNSET:
            field_dict["wait_event"] = wait_event
        if wait_event_type is not UNSET:
            field_dict["wait_event_type"] = wait_event_type
        if xact_start is not UNSET:
            field_dict["xact_start"] = xact_start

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
        pid = d.pop("pid")

        def _parse_application_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        application_name = _parse_application_name(d.pop("application_name", UNSET))

        def _parse_backend_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backend_start_type_0 = datetime.datetime.fromisoformat(data)

                return backend_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        backend_start = _parse_backend_start(d.pop("backend_start", UNSET))

        blocked_by = cast(list[int], d.pop("blocked_by", UNSET))

        def _parse_client_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_address = _parse_client_address(d.pop("client_address", UNSET))

        def _parse_client_hostname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_hostname = _parse_client_hostname(d.pop("client_hostname", UNSET))

        def _parse_database(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        database = _parse_database(d.pop("database", UNSET))

        def _parse_database_oid(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        database_oid = _parse_database_oid(d.pop("database_oid", UNSET))

        def _parse_native_query_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        native_query_id = _parse_native_query_id(d.pop("native_query_id", UNSET))

        def _parse_query_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                query_start_type_0 = datetime.datetime.fromisoformat(data)

                return query_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        query_start = _parse_query_start(d.pop("query_start", UNSET))

        query_text = d.pop("query_text", UNSET)

        _query_text_kind = d.pop("query_text_kind", UNSET)
        query_text_kind: (
            PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind | Unset
        )
        if isinstance(_query_text_kind, Unset) or _query_text_kind is None:
            query_text_kind = UNSET
        else:
            query_text_kind = (
                PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind(
                    _query_text_kind
                )
            )

        def _parse_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_id = _parse_run_id(d.pop("run_id", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_state_change(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_change_type_0 = datetime.datetime.fromisoformat(data)

                return state_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        state_change = _parse_state_change(d.pop("state_change", UNSET))

        def _parse_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        def _parse_user_oid(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_oid = _parse_user_oid(d.pop("user_oid", UNSET))

        def _parse_wait_event(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wait_event = _parse_wait_event(d.pop("wait_event", UNSET))

        def _parse_wait_event_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wait_event_type = _parse_wait_event_type(d.pop("wait_event_type", UNSET))

        def _parse_xact_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                xact_start_type_0 = datetime.datetime.fromisoformat(data)

                return xact_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        xact_start = _parse_xact_start(d.pop("xact_start", UNSET))

        postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity = cls(
            pid=pid,
            application_name=application_name,
            backend_start=backend_start,
            blocked_by=blocked_by,
            client_address=client_address,
            client_hostname=client_hostname,
            database=database,
            database_oid=database_oid,
            native_query_id=native_query_id,
            query_start=query_start,
            query_text=query_text,
            query_text_kind=query_text_kind,
            run_id=run_id,
            state=state,
            state_change=state_change,
            user=user,
            user_oid=user_oid,
            wait_event=wait_event,
            wait_event_type=wait_event_type,
            xact_start=xact_start,
        )

        postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity.additional_properties = d
        return postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity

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
