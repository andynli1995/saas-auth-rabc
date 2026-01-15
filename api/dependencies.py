"""FastAPI dependencies."""

from fastapi import Depends, HTTPException

from domain.organization import Organization
from domain.permission import Permission
from domain.user import User
from services.authorization_policy import AuthorizationPolicy
from services.authorization_result import AuthorizationResult
from services.membership_repository import MembershipRepository


def get_membership_repository() -> MembershipRepository:
    """Dependency for membership repository."""
    return MembershipRepository()


def get_authorization_policy(
    membership_repository: MembershipRepository = Depends(get_membership_repository),
) -> AuthorizationPolicy:
    """Dependency for authorization policy."""
    return AuthorizationPolicy(membership_repository)


def require_permission(
    permission_name: str,
    organization_id: str,
    user_id: str,
    authorization_policy: AuthorizationPolicy,
) -> None:
    """
    Require a permission for the current user in the given organization.

    Raises HTTPException if permission is denied.
    """
    user = User(id=user_id, email="")
    organization = Organization(id=organization_id, name="")
    permission = Permission(name=permission_name)

    result = authorization_policy.check(user, organization, permission)

    if result == AuthorizationResult.DENY:
        raise HTTPException(status_code=403, detail="Permission denied")
