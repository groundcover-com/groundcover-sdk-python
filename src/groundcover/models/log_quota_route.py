from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.log_quota_route_stages_item import LogQuotaRouteStagesItem

if TYPE_CHECKING:
    from ..models.log_quota_route_destination import LogQuotaRouteDestination


T = TypeVar("T", bound="LogQuotaRoute")


@_attrs_define
class LogQuotaRoute:
    """
    Attributes:
        destinations (list[LogQuotaRouteDestination]):
        id (str):
        name (str):
        stages (list[LogQuotaRouteStagesItem]): The alerts the route catches.
    """

    destinations: list[LogQuotaRouteDestination]
    id: str
    name: str
    stages: list[LogQuotaRouteStagesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        destinations = []
        for destinations_item_data in self.destinations:
            destinations_item = destinations_item_data.to_dict()
            destinations.append(destinations_item)

        id = self.id

        name = self.name

        stages = []
        for stages_item_data in self.stages:
            stages_item = stages_item_data.value
            stages.append(stages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "destinations": destinations,
                "id": id,
                "name": name,
                "stages": stages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.log_quota_route_destination import LogQuotaRouteDestination

        d = dict(src_dict)
        destinations = []
        _destinations = d.pop("destinations")
        for destinations_item_data in _destinations:
            destinations_item = LogQuotaRouteDestination.from_dict(destinations_item_data)

            destinations.append(destinations_item)

        id = d.pop("id")

        name = d.pop("name")

        stages = []
        _stages = d.pop("stages")
        for stages_item_data in _stages:
            stages_item = LogQuotaRouteStagesItem(stages_item_data)

            stages.append(stages_item)

        log_quota_route = cls(
            destinations=destinations,
            id=id,
            name=name,
            stages=stages,
        )

        log_quota_route.additional_properties = d
        return log_quota_route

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
