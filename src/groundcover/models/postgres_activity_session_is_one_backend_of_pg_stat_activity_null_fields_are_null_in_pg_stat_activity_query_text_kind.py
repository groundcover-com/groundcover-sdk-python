from __future__ import annotations

from enum import Enum


class PostgresActivitySessionIsOneBackendOfPgStatActivityNullFieldsAreNullInPgStatActivityQueryTextKind(str, Enum):
    CURRENT = "current"
    LAST = "last"

    def __str__(self) -> str:
        return str(self.value)
