from __future__ import annotations

from enum import Enum


class LogQuotaRequestGroupByItem(str, Enum):
    CLUSTER = "cluster"
    ENV = "env"
    LEVEL = "level"
    NAMESPACE = "namespace"
    SOURCE = "source"
    WORKLOAD = "workload"

    def __str__(self) -> str:
        return str(self.value)
