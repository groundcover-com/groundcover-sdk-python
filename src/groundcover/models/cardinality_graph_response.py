from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sample_pair import SamplePair


T = TypeVar("T", bound="CardinalityGraphResponse")


@_attrs_define
class CardinalityGraphResponse:
    """
    Attributes:
        velocity (list[SamplePair] | None): One sample per three-hour bucket that has series, oldest first. Null when no
            bucket has any.
    """

    velocity: list[SamplePair] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        velocity: list[dict[str, Any]] | None
        if isinstance(self.velocity, list):
            velocity = []
            for velocity_type_0_item_data in self.velocity:
                velocity_type_0_item = velocity_type_0_item_data.to_dict()
                velocity.append(velocity_type_0_item)

        else:
            velocity = self.velocity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "velocity": velocity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sample_pair import SamplePair

        d = dict(src_dict)

        def _parse_velocity(data: object) -> list[SamplePair] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                velocity_type_0 = []
                _velocity_type_0 = data
                for velocity_type_0_item_data in _velocity_type_0:
                    velocity_type_0_item = SamplePair.from_dict(velocity_type_0_item_data)

                    velocity_type_0.append(velocity_type_0_item)

                return velocity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SamplePair] | None, data)

        velocity = _parse_velocity(d.pop("velocity"))

        cardinality_graph_response = cls(
            velocity=velocity,
        )

        cardinality_graph_response.additional_properties = d
        return cardinality_graph_response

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
