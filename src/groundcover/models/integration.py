from __future__ import annotations

import datetime

from .._datetime_compat import parse_datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.details import Details


T = TypeVar("T", bound="Integration")


@_attrs_define
class Integration:
    """
    Attributes:
        can_notify (bool | Unset):
        can_query (bool | Unset):
        can_setup_webhook (bool | Unset):
        description (str | Unset):
        details (Details | Unset):
        display_name (str | Unset):
        handler (str | Unset):
        id (str | Unset):
        installation_time (datetime.datetime | Unset):
        installed (bool | Unset):
        installed_by (str | Unset):
        last_alert_received (datetime.datetime | Unset):
        last_pull_time (datetime.datetime | Unset):
        linked (bool | Unset):
        supports_webhook (bool | Unset):
        type_ (str | Unset):
    """

    can_notify: bool | Unset = UNSET
    can_query: bool | Unset = UNSET
    can_setup_webhook: bool | Unset = UNSET
    description: str | Unset = UNSET
    details: Details | Unset = UNSET
    display_name: str | Unset = UNSET
    handler: str | Unset = UNSET
    id: str | Unset = UNSET
    installation_time: datetime.datetime | Unset = UNSET
    installed: bool | Unset = UNSET
    installed_by: str | Unset = UNSET
    last_alert_received: datetime.datetime | Unset = UNSET
    last_pull_time: datetime.datetime | Unset = UNSET
    linked: bool | Unset = UNSET
    supports_webhook: bool | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_notify = self.can_notify

        can_query = self.can_query

        can_setup_webhook = self.can_setup_webhook

        description = self.description

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        display_name = self.display_name

        handler = self.handler

        id = self.id

        installation_time: str | Unset = UNSET
        if not isinstance(self.installation_time, Unset):
            installation_time = self.installation_time.isoformat()

        installed = self.installed

        installed_by = self.installed_by

        last_alert_received: str | Unset = UNSET
        if not isinstance(self.last_alert_received, Unset):
            last_alert_received = self.last_alert_received.isoformat()

        last_pull_time: str | Unset = UNSET
        if not isinstance(self.last_pull_time, Unset):
            last_pull_time = self.last_pull_time.isoformat()

        linked = self.linked

        supports_webhook = self.supports_webhook

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_notify is not UNSET:
            field_dict["can_notify"] = can_notify
        if can_query is not UNSET:
            field_dict["can_query"] = can_query
        if can_setup_webhook is not UNSET:
            field_dict["can_setup_webhook"] = can_setup_webhook
        if description is not UNSET:
            field_dict["description"] = description
        if details is not UNSET:
            field_dict["details"] = details
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if handler is not UNSET:
            field_dict["handler"] = handler
        if id is not UNSET:
            field_dict["id"] = id
        if installation_time is not UNSET:
            field_dict["installation_time"] = installation_time
        if installed is not UNSET:
            field_dict["installed"] = installed
        if installed_by is not UNSET:
            field_dict["installed_by"] = installed_by
        if last_alert_received is not UNSET:
            field_dict["last_alert_received"] = last_alert_received
        if last_pull_time is not UNSET:
            field_dict["last_pull_time"] = last_pull_time
        if linked is not UNSET:
            field_dict["linked"] = linked
        if supports_webhook is not UNSET:
            field_dict["supports_webhook"] = supports_webhook
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.details import Details

        d = dict(src_dict)
        can_notify = d.pop("can_notify", UNSET)

        can_query = d.pop("can_query", UNSET)

        can_setup_webhook = d.pop("can_setup_webhook", UNSET)

        description = d.pop("description", UNSET)

        _details = d.pop("details", UNSET)
        details: Details | Unset
        if isinstance(_details, Unset) or _details is None:
            details = UNSET
        else:
            details = Details.from_dict(_details)

        display_name = d.pop("display_name", UNSET)

        handler = d.pop("handler", UNSET)

        id = d.pop("id", UNSET)

        _installation_time = d.pop("installation_time", UNSET)
        installation_time: datetime.datetime | Unset
        if isinstance(_installation_time, Unset) or _installation_time is None:
            installation_time = UNSET
        else:
            installation_time = parse_datetime(_installation_time)

        installed = d.pop("installed", UNSET)

        installed_by = d.pop("installed_by", UNSET)

        _last_alert_received = d.pop("last_alert_received", UNSET)
        last_alert_received: datetime.datetime | Unset
        if isinstance(_last_alert_received, Unset) or _last_alert_received is None:
            last_alert_received = UNSET
        else:
            last_alert_received = parse_datetime(_last_alert_received)

        _last_pull_time = d.pop("last_pull_time", UNSET)
        last_pull_time: datetime.datetime | Unset
        if isinstance(_last_pull_time, Unset) or _last_pull_time is None:
            last_pull_time = UNSET
        else:
            last_pull_time = parse_datetime(_last_pull_time)

        linked = d.pop("linked", UNSET)

        supports_webhook = d.pop("supports_webhook", UNSET)

        type_ = d.pop("type", UNSET)

        integration = cls(
            can_notify=can_notify,
            can_query=can_query,
            can_setup_webhook=can_setup_webhook,
            description=description,
            details=details,
            display_name=display_name,
            handler=handler,
            id=id,
            installation_time=installation_time,
            installed=installed,
            installed_by=installed_by,
            last_alert_received=last_alert_received,
            last_pull_time=last_pull_time,
            linked=linked,
            supports_webhook=supports_webhook,
            type_=type_,
        )

        integration.additional_properties = d
        return integration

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
