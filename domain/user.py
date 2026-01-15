"""User domain model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """Represents a user in the system."""

    id: str
    email: str
