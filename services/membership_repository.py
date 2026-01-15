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
        """Add or update a membership."""
        # Remove existing membership for same user and organization
        self._memberships = [
            m
            for m in self._memberships
            if not (
                m.user.id == membership.user.id
                and m.organization.id == membership.organization.id
            )
        ]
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
