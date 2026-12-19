from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_velocity_with_labels import MetricVelocityWithLabels


T = TypeVar("T", bound="PVCThroughputResponse")


@_attrs_define
class PVCThroughputResponse:
    """
    Attributes:
        reads (list[MetricVelocityWithLabels] | Unset):
        writes (list[MetricVelocityWithLabels] | Unset):
    """

    reads: list[MetricVelocityWithLabels] | Unset = UNSET
    writes: list[MetricVelocityWithLabels] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reads: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reads, Unset):
            reads = []
            for reads_item_data in self.reads:
                reads_item = reads_item_data.to_dict()
                reads.append(reads_item)

        writes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.writes, Unset):
            writes = []
            for writes_item_data in self.writes:
                writes_item = writes_item_data.to_dict()
                writes.append(writes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reads is not UNSET:
            field_dict["reads"] = reads
        if writes is not UNSET:
            field_dict["writes"] = writes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_velocity_with_labels import MetricVelocityWithLabels

        d = dict(src_dict)
        _reads = d.pop("reads", UNSET)
        reads: list[MetricVelocityWithLabels] | Unset = UNSET
        if _reads is not UNSET:
            reads = []
            for reads_item_data in _reads:
                reads_item = MetricVelocityWithLabels.from_dict(reads_item_data)

                reads.append(reads_item)

        _writes = d.pop("writes", UNSET)
        writes: list[MetricVelocityWithLabels] | Unset = UNSET
        if _writes is not UNSET:
            writes = []
            for writes_item_data in _writes:
                writes_item = MetricVelocityWithLabels.from_dict(writes_item_data)

                writes.append(writes_item)

        pvc_throughput_response = cls(
            reads=reads,
            writes=writes,
        )

        pvc_throughput_response.additional_properties = d
        return pvc_throughput_response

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
