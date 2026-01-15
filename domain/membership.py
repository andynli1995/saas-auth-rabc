"""Membership domain model."""

from dataclasses import dataclass

from domain.organization import Organization
from domain.role import Role
from domain.user import User


@dataclass(frozen=True)
class Membership:
    """Represents a user's membership in an organization with a role."""

    user: User
    organization: Organization
    role: Role
