from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.labels_cardinality_result_processed import LabelsCardinalityResultProcessed


T = TypeVar("T", bound="LabelsCardinalityResponse")


@_attrs_define
class LabelsCardinalityResponse:
    """
    Attributes:
        labels_cardinality (list[LabelsCardinalityResultProcessed]): The metric's labels, highest cardinality first.
        metric (str): The requested metric name.
    """

    labels_cardinality: list[LabelsCardinalityResultProcessed]
    metric: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        labels_cardinality = []
        for labels_cardinality_item_data in self.labels_cardinality:
            labels_cardinality_item = labels_cardinality_item_data.to_dict()
            labels_cardinality.append(labels_cardinality_item)

        metric = self.metric

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "labelsCardinality": labels_cardinality,
                "metric": metric,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.labels_cardinality_result_processed import LabelsCardinalityResultProcessed

        d = dict(src_dict)
        labels_cardinality = []
        _labels_cardinality = d.pop("labelsCardinality")
        for labels_cardinality_item_data in _labels_cardinality:
            labels_cardinality_item = LabelsCardinalityResultProcessed.from_dict(labels_cardinality_item_data)

            labels_cardinality.append(labels_cardinality_item)

        metric = d.pop("metric")

        labels_cardinality_response = cls(
            labels_cardinality=labels_cardinality,
            metric=metric,
        )

        labels_cardinality_response.additional_properties = d
        return labels_cardinality_response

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
