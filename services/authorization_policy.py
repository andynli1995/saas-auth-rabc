"""Authorization policy evaluation."""

from domain.membership import Membership
from domain.organization import Organization
from domain.permission import Permission
from domain.user import User
from services.authorization_result import AuthorizationResult
from services.membership_repository import MembershipRepository


class AuthorizationPolicy:
    """Evaluates authorization policies for organization-scoped access."""

    def __init__(self, membership_repository: MembershipRepository) -> None:
        self._membership_repository = membership_repository

    def check(
        self,
        user: User,
        organization: Organization,
        permission: Permission,
    ) -> AuthorizationResult:
        """
        Check if a user has a permission in an organization.

        Returns DENY if:
        - User is not a member of the organization
        - User's role does not have the required permission

        Returns ALLOW only if user is a member with the required permission.
        """
        membership = self._membership_repository.find(user, organization)

        if membership is None:
            return AuthorizationResult.DENY

        if not membership.role.has_permission(permission):
            return AuthorizationResult.DENY

        return AuthorizationResult.ALLOW
