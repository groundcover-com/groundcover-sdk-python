from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mysql_activity_response_is_a_my_sql_activity_commands_state_result_is_set_once_the_status_is_succeeded_status import (
    MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceededStatus,
)
from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mysql_activity_snapshot import MysqlActivitySnapshot


T = TypeVar("T", bound="MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceeded")


@_attrs_define
class MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceeded:
    """
    Attributes:
        id (str):
        status (MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceededStatus):
        error (str | Unset): Why the command failed, such as the agent not reaching the database.
        result (MysqlActivitySnapshot | Unset): MysqlActivitySnapshot is the server's activity at one moment, or the
            error the database returned instead. With
            db_error, it holds nothing else.
    """

    id: str
    status: MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceededStatus
    error: str | Unset = UNSET
    result: MysqlActivitySnapshot | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        error = self.error

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mysql_activity_snapshot import MysqlActivitySnapshot

        d = dict(src_dict)
        id = d.pop("id")

        status = MysqlActivityResponseIsAMySQLActivityCommandsStateResultIsSetOnceTheStatusIsSucceededStatus(
            d.pop("status")
        )

        error = d.pop("error", UNSET)

        _result = d.pop("result", UNSET)
        result: MysqlActivitySnapshot | Unset
        if isinstance(_result, Unset) or _result is None:
            result = UNSET
        else:
            result = MysqlActivitySnapshot.from_dict(_result)

        mysql_activity_response_is_a_my_sql_activity_commands_state_result_is_set_once_the_status_is_succeeded = cls(
            id=id,
            status=status,
            error=error,
            result=result,
        )

        mysql_activity_response_is_a_my_sql_activity_commands_state_result_is_set_once_the_status_is_succeeded.additional_properties = d
        return mysql_activity_response_is_a_my_sql_activity_commands_state_result_is_set_once_the_status_is_succeeded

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
