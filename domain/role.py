"""Role domain model."""

from dataclasses import dataclass
from typing import Set

from domain.permission import Permission


@dataclass(frozen=True)
class Role:
    """Represents a role with associated permissions."""

    name: str
    permissions: Set[Permission]

    def has_permission(self, permission: Permission) -> bool:
        """Check if this role has the given permission."""
        return permission in self.permissions
