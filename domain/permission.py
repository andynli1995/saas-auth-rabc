"""Permission domain model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Permission:
    """Represents a permission that can be granted to a role."""

    name: str

    def __str__(self) -> str:
        return self.name
