from __future__ import annotations

from enum import Enum


class ExplainAvailabilityReason(str, Enum):
    AGENT_OUTDATED = "agent_outdated"
    INTEGRATION_PAUSED = "integration_paused"
    NOT_PERMITTED = "not_permitted"
    NO_INTEGRATION = "no_integration"
    NO_LIVE_AGENT = "no_live_agent"
    NO_QUERY = "no_query"
    PARAMS_MASKED = "params_masked"
    PARAMS_UNREADABLE = "params_unreadable"
    PARAMS_UNSUPPORTED = "params_unsupported"
    QUERY_TRUNCATED = "query_truncated"
    UNSUPPORTED_ENGINE = "unsupported_engine"

    def __str__(self) -> str:
        return str(self.value)
