from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._generated_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_skill_validation_issue_identifies_an_invalid_field_or_value_in_the_request_ctx import (
        AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx,
    )


T = TypeVar("T", bound="AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequest")


@_attrs_define
class AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequest:
    """
    Attributes:
        loc (list[Any]): Field names and integer indices locating the invalid value.
        msg (str):
        type_ (str):
        ctx (AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx | Unset):
        input_ (Any | Unset):
    """

    loc: list[Any]
    msg: str
    type_: str
    ctx: AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx | Unset = UNSET
    input_: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        loc = self.loc

        msg = self.msg

        type_ = self.type_

        ctx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ctx, Unset):
            ctx = self.ctx.to_dict()

        input_ = self.input_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "loc": loc,
                "msg": msg,
                "type": type_,
            }
        )
        if ctx is not UNSET:
            field_dict["ctx"] = ctx
        if input_ is not UNSET:
            field_dict["input"] = input_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_skill_validation_issue_identifies_an_invalid_field_or_value_in_the_request_ctx import (
            AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx,
        )

        d = dict(src_dict)
        loc = cast(list[Any], d.pop("loc"))

        msg = d.pop("msg")

        type_ = d.pop("type")

        _ctx = d.pop("ctx", UNSET)
        ctx: AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx | Unset
        if isinstance(_ctx, Unset) or _ctx is None:
            ctx = UNSET
        else:
            ctx = AgentSkillValidationIssueIdentifiesAnInvalidFieldOrValueInTheRequestCtx.from_dict(_ctx)

        input_ = d.pop("input", UNSET)

        agent_skill_validation_issue_identifies_an_invalid_field_or_value_in_the_request = cls(
            loc=loc,
            msg=msg,
            type_=type_,
            ctx=ctx,
            input_=input_,
        )

        agent_skill_validation_issue_identifies_an_invalid_field_or_value_in_the_request.additional_properties = d
        return agent_skill_validation_issue_identifies_an_invalid_field_or_value_in_the_request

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
