from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.a_field_left_out_takes_its_default_method import AFieldLeftOutTakesItsDefaultMethod
from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connected_app_params_maps_each_connected_app_id_to_its_per_app_delivery_options import (
        ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions,
    )


T = TypeVar("T", bound="AFieldLeftOutTakesItsDefault")


@_attrs_define
class AFieldLeftOutTakesItsDefault:
    """
    Attributes:
        block_enabled (bool | Unset):
        connected_app_params (ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions | Unset): Requires
            backend version >= 1.11.916; older backends reject this field with a
            validation error rather than silently dropping the configured options.
        connected_apps (list[str] | Unset):
        method (AFieldLeftOutTakesItsDefaultMethod | Unset):
        warning_enabled (bool | Unset):
        warning_percent (int | Unset):
    """

    block_enabled: bool | Unset = UNSET
    connected_app_params: ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions | Unset = UNSET
    connected_apps: list[str] | Unset = UNSET
    method: AFieldLeftOutTakesItsDefaultMethod | Unset = UNSET
    warning_enabled: bool | Unset = UNSET
    warning_percent: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_enabled = self.block_enabled

        connected_app_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connected_app_params, Unset):
            connected_app_params = self.connected_app_params.to_dict()

        connected_apps: list[str] | Unset = UNSET
        if not isinstance(self.connected_apps, Unset):
            connected_apps = self.connected_apps

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        warning_enabled = self.warning_enabled

        warning_percent = self.warning_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_enabled is not UNSET:
            field_dict["blockEnabled"] = block_enabled
        if connected_app_params is not UNSET:
            field_dict["connectedAppParams"] = connected_app_params
        if connected_apps is not UNSET:
            field_dict["connectedApps"] = connected_apps
        if method is not UNSET:
            field_dict["method"] = method
        if warning_enabled is not UNSET:
            field_dict["warningEnabled"] = warning_enabled
        if warning_percent is not UNSET:
            field_dict["warningPercent"] = warning_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connected_app_params_maps_each_connected_app_id_to_its_per_app_delivery_options import (
            ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions,
        )

        d = dict(src_dict)
        block_enabled = d.pop("blockEnabled", UNSET)

        _connected_app_params = d.pop("connectedAppParams", UNSET)
        connected_app_params: ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions | Unset
        if isinstance(_connected_app_params, Unset) or _connected_app_params is None:
            connected_app_params = UNSET
        else:
            connected_app_params = ConnectedAppParamsMapsEachConnectedAppIDToItsPerAppDeliveryOptions.from_dict(
                _connected_app_params
            )

        connected_apps = cast(list[str], d.pop("connectedApps", UNSET))

        _method = d.pop("method", UNSET)
        method: AFieldLeftOutTakesItsDefaultMethod | Unset
        if isinstance(_method, Unset) or _method is None:
            method = UNSET
        else:
            method = AFieldLeftOutTakesItsDefaultMethod(_method)

        warning_enabled = d.pop("warningEnabled", UNSET)

        warning_percent = d.pop("warningPercent", UNSET)

        a_field_left_out_takes_its_default = cls(
            block_enabled=block_enabled,
            connected_app_params=connected_app_params,
            connected_apps=connected_apps,
            method=method,
            warning_enabled=warning_enabled,
            warning_percent=warning_percent,
        )

        a_field_left_out_takes_its_default.additional_properties = d
        return a_field_left_out_takes_its_default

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
