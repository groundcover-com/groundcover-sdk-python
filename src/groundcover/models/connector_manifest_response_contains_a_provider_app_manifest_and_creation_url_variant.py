from __future__ import annotations

from enum import Enum


class ConnectorManifestResponseContainsAProviderAppManifestAndCreationURLVariant(str, Enum):
    GOV = "gov"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)
