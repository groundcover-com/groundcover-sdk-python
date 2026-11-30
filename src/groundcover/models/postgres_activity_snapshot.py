from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.explain_db_error_is_the_error_the_database_returned_instead_of_a_plan import (
        ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan,
    )
    from ..models.postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity import (
        PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity,
    )


T = TypeVar("T", bound="PostgresActivitySnapshot")


@_attrs_define
class PostgresActivitySnapshot:
    """PostgresActivitySnapshot is the server's activity at one moment, read from pg_stat_activity, or the error the
    database returned instead. With db_error, it holds nothing else.

        Attributes:
            collected_at (datetime.datetime | Unset): When the database read the activity, by its own clock. Set unless
                db_error is.
            db_error (ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan | Unset):
            sessions (list[PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity] | Unset):
                The sessions active, idle in a transaction or blocking one, blockers and lock waiters first. A list, empty
                when there are none, unless db_error is set.
            truncated (bool | Unset): Sessions were left out past the snapshot's row or size bound. Absent when none were.
    """

    collected_at: datetime.datetime | Unset = UNSET
    db_error: ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan | Unset = UNSET
    sessions: list[PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collected_at: str | Unset = UNSET
        if not isinstance(self.collected_at, Unset):
            collected_at = self.collected_at.isoformat()

        db_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.db_error, Unset):
            db_error = self.db_error.to_dict()

        sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sessions, Unset):
            sessions = []
            for sessions_item_data in self.sessions:
                sessions_item = sessions_item_data.to_dict()
                sessions.append(sessions_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if collected_at is not UNSET:
            field_dict["collected_at"] = collected_at
        if db_error is not UNSET:
            field_dict["db_error"] = db_error
        if sessions is not UNSET:
            field_dict["sessions"] = sessions
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.explain_db_error_is_the_error_the_database_returned_instead_of_a_plan import (
            ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan,
        )
        from ..models.postgres_activity_session_is_one_backend_of_pg_stat_activity_null_fields_are_null_in_pg_stat_activity import (
            PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity,
        )

        d = dict(src_dict)
        _collected_at = d.pop("collected_at", UNSET)
        collected_at: datetime.datetime | Unset
        if isinstance(_collected_at, Unset) or _collected_at is None:
            collected_at = UNSET
        else:
            collected_at = parse_datetime(_collected_at)

        _db_error = d.pop("db_error", UNSET)
        db_error: ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan | Unset
        if isinstance(_db_error, Unset) or _db_error is None:
            db_error = UNSET
        else:
            db_error = ExplainDBErrorIsTheErrorTheDatabaseReturnedInsteadOfAPlan.from_dict(_db_error)

        _sessions = d.pop("sessions", UNSET)
        sessions: list[PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity] | Unset = (
            UNSET
        )
        if _sessions is not UNSET:
            sessions = []
            for sessions_item_data in _sessions:
                sessions_item = (
                    PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivity.from_dict(
                        sessions_item_data
                    )
                )

                sessions.append(sessions_item)

        truncated = d.pop("truncated", UNSET)

        postgres_activity_snapshot = cls(
            collected_at=collected_at,
            db_error=db_error,
            sessions=sessions,
            truncated=truncated,
        )

        postgres_activity_snapshot.additional_properties = d
        return postgres_activity_snapshot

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
