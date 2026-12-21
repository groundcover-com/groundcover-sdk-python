from __future__ import annotations

from enum import Enum


class AgentDecisionModelProviderConfigProvider(str, Enum):
    OPENAI = "openai"
    TYPESAFE = "typesafe"

    def __str__(self) -> str:
        return str(self.value)
