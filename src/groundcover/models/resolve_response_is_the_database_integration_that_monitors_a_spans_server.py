from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.database_server_names_a_monitored_database_server_the_way_the_caller_sees_it_by_address_from_a_cluster_and_env import (
        DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv,
    )
    from ..models.explain_availability import ExplainAvailability
    from ..models.resolved_integration import ResolvedIntegration


T = TypeVar("T", bound="ResolveResponseIsTheDatabaseIntegrationThatMonitorsASpansServer")


@_attrs_define
class ResolveResponseIsTheDatabaseIntegrationThatMonitorsASpansServer:
    """
    Attributes:
        explain (ExplainAvailability):
        engine (str | Unset): postgresql, clickhouse or mysql.
        integration (ResolvedIntegration | Unset):
        server (DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv | Unset):
    """

    explain: ExplainAvailability
    engine: str | Unset = UNSET
    integration: ResolvedIntegration | Unset = UNSET
    server: DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        explain = self.explain.to_dict()

        engine = self.engine

        integration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.integration, Unset):
            integration = self.integration.to_dict()

        server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.server, Unset):
            server = self.server.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "explain": explain,
            }
        )
        if engine is not UNSET:
            field_dict["engine"] = engine
        if integration is not UNSET:
            field_dict["integration"] = integration
        if server is not UNSET:
            field_dict["server"] = server

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_server_names_a_monitored_database_server_the_way_the_caller_sees_it_by_address_from_a_cluster_and_env import (
            DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv,
        )
        from ..models.explain_availability import ExplainAvailability
        from ..models.resolved_integration import ResolvedIntegration

        d = dict(src_dict)
        explain = ExplainAvailability.from_dict(d.pop("explain"))

        engine = d.pop("engine", UNSET)

        _integration = d.pop("integration", UNSET)
        integration: ResolvedIntegration | Unset
        if isinstance(_integration, Unset) or _integration is None:
            integration = UNSET
        else:
            integration = ResolvedIntegration.from_dict(_integration)

        _server = d.pop("server", UNSET)
        server: DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv | Unset
        if isinstance(_server, Unset) or _server is None:
            server = UNSET
        else:
            server = (
                DatabaseServerNamesAMonitoredDatabaseServerTheWayTheCallerSeesItByAddressFromAClusterAndEnv.from_dict(
                    _server
                )
            )

        resolve_response_is_the_database_integration_that_monitors_a_spans_server = cls(
            explain=explain,
            engine=engine,
            integration=integration,
            server=server,
        )

        resolve_response_is_the_database_integration_that_monitors_a_spans_server.additional_properties = d
        return resolve_response_is_the_database_integration_that_monitors_a_spans_server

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
