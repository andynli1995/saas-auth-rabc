"""Organization domain model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Organization:
    """Represents an organization (tenant) in the system."""

    id: str
    name: str
