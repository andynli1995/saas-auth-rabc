"""Repository for membership lookups."""

from typing import Optional

from domain.membership import Membership
from domain.organization import Organization
from domain.user import User


class MembershipRepository:
    """In-memory repository for memberships."""

    def __init__(self) -> None:
        self._memberships: list[Membership] = []

    def add(self, membership: Membership) -> None:
        """Add a membership."""
        self._memberships.append(membership)

    def find(self, user: User, organization: Organization) -> Optional[Membership]:
        """Find a membership for a user in an organization."""
        for membership in self._memberships:
            if (
                membership.user.id == user.id
                and membership.organization.id == organization.id
            ):
                return membership
        return None
