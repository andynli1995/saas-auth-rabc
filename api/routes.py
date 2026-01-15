"""API routes."""

from fastapi import APIRouter, Depends, Header

from api.dependencies import (
    get_authorization_policy,
    get_membership_repository,
    require_permission,
)
from domain.organization import Organization
from domain.permission import Permission
from domain.user import User
from services.authorization_policy import AuthorizationPolicy
from services.membership_repository import MembershipRepository

router = APIRouter()


@router.get("/organizations/{organization_id}/check")
def check_permission(
    organization_id: str,
    permission: str,
    user_id: str = Header(..., alias="X-User-Id"),
    authorization_policy: AuthorizationPolicy = Depends(get_authorization_policy),
) -> dict:
    """
    Check if a user has a permission in an organization.

    Returns {"allowed": true} or {"allowed": false}.
    """
    user = User(id=user_id, email="")
    org = Organization(id=organization_id, name="")
    perm = Permission(name=permission)

    result = authorization_policy.check(user, org, perm)

    return {"allowed": result.value == "allow"}


@router.post("/organizations/{organization_id}/members")
def create_membership(
    organization_id: str,
    user_id: str,
    role_name: str,
    user_id_header: str = Header(..., alias="X-User-Id"),
    membership_repository: MembershipRepository = Depends(get_membership_repository),
    authorization_policy: AuthorizationPolicy = Depends(get_authorization_policy),
) -> dict:
    """
    Create a membership (requires admin permission).

    This endpoint demonstrates permission checking via dependency injection.
    """
    require_permission(
        "admin",
        organization_id,
        user_id_header,
        authorization_policy,
    )

    # In a real system, we'd look up the role from a repository
    # For now, this is a placeholder that shows the authorization check
    return {"message": "Membership creation not yet implemented"}
