"""Tests for authorization policy."""

import pytest

from domain.organization import Organization
from domain.permission import Permission
from domain.role import Role
from domain.user import User
from domain.membership import Membership
from services.authorization_policy import AuthorizationPolicy
from services.authorization_result import AuthorizationResult
from services.membership_repository import MembershipRepository


@pytest.fixture
def membership_repository() -> MembershipRepository:
    """Create a membership repository for testing."""
    return MembershipRepository()


@pytest.fixture
def authorization_policy(
    membership_repository: MembershipRepository,
) -> AuthorizationPolicy:
    """Create an authorization policy for testing."""
    return AuthorizationPolicy(membership_repository)


@pytest.fixture
def user() -> User:
    """Create a test user."""
    return User(id="user-1", email="user@example.com")


@pytest.fixture
def org_a() -> Organization:
    """Create test organization A."""
    return Organization(id="org-a", name="Organization A")


@pytest.fixture
def org_b() -> Organization:
    """Create test organization B."""
    return Organization(id="org-b", name="Organization B")


@pytest.fixture
def read_permission() -> Permission:
    """Create a read permission."""
    return Permission(name="read")


@pytest.fixture
def write_permission() -> Permission:
    """Create a write permission."""
    return Permission(name="write")


def test_denies_access_when_user_not_member(
    authorization_policy: AuthorizationPolicy,
    user: User,
    org_a: Organization,
    read_permission: Permission,
) -> None:
    """User without membership is denied access."""
    result = authorization_policy.check(user, org_a, read_permission)
    assert result == AuthorizationResult.DENY


def test_denies_access_when_user_lacks_permission(
    authorization_policy: AuthorizationPolicy,
    membership_repository: MembershipRepository,
    user: User,
    org_a: Organization,
    read_permission: Permission,
    write_permission: Permission,
) -> None:
    """User with membership but wrong permission is denied."""
    role = Role(name="viewer", permissions={read_permission})
    membership = Membership(user=user, organization=org_a, role=role)
    membership_repository.add(membership)

    result = authorization_policy.check(user, org_a, write_permission)
    assert result == AuthorizationResult.DENY


def test_allows_access_when_user_has_permission(
    authorization_policy: AuthorizationPolicy,
    membership_repository: MembershipRepository,
    user: User,
    org_a: Organization,
    read_permission: Permission,
) -> None:
    """User with membership and correct permission is allowed."""
    role = Role(name="viewer", permissions={read_permission})
    membership = Membership(user=user, organization=org_a, role=role)
    membership_repository.add(membership)

    result = authorization_policy.check(user, org_a, read_permission)
    assert result == AuthorizationResult.ALLOW


def test_denies_cross_organization_access(
    authorization_policy: AuthorizationPolicy,
    membership_repository: MembershipRepository,
    user: User,
    org_a: Organization,
    org_b: Organization,
    read_permission: Permission,
) -> None:
    """User cannot access organization they are not a member of."""
    role = Role(name="admin", permissions={read_permission})
    membership = Membership(user=user, organization=org_a, role=role)
    membership_repository.add(membership)

    # User is member of org_a, tries to access org_b
    result = authorization_policy.check(user, org_b, read_permission)
    assert result == AuthorizationResult.DENY


def test_role_change_affects_permissions(
    authorization_policy: AuthorizationPolicy,
    membership_repository: MembershipRepository,
    user: User,
    org_a: Organization,
    read_permission: Permission,
    write_permission: Permission,
) -> None:
    """Changing a user's role changes their permissions."""
    # Start with read-only role
    viewer_role = Role(name="viewer", permissions={read_permission})
    membership = Membership(user=user, organization=org_a, role=viewer_role)
    membership_repository.add(membership)

    assert (
        authorization_policy.check(user, org_a, read_permission)
        == AuthorizationResult.ALLOW
    )
    assert (
        authorization_policy.check(user, org_a, write_permission)
        == AuthorizationResult.DENY
    )

    # Update to admin role with write permission
    admin_role = Role(name="admin", permissions={read_permission, write_permission})
    updated_membership = Membership(user=user, organization=org_a, role=admin_role)
    membership_repository.add(updated_membership)

    assert (
        authorization_policy.check(user, org_a, read_permission)
        == AuthorizationResult.ALLOW
    )
    assert (
        authorization_policy.check(user, org_a, write_permission)
        == AuthorizationResult.ALLOW
    )


def test_multiple_users_same_organization(
    authorization_policy: AuthorizationPolicy,
    membership_repository: MembershipRepository,
    org_a: Organization,
    read_permission: Permission,
) -> None:
    """Multiple users can have different roles in the same organization."""
    user1 = User(id="user-1", email="user1@example.com")
    user2 = User(id="user-2", email="user2@example.com")

    viewer_role = Role(name="viewer", permissions={read_permission})
    no_access_role = Role(name="guest", permissions=set())

    membership1 = Membership(user=user1, organization=org_a, role=viewer_role)
    membership2 = Membership(user=user2, organization=org_a, role=no_access_role)

    membership_repository.add(membership1)
    membership_repository.add(membership2)

    assert (
        authorization_policy.check(user1, org_a, read_permission)
        == AuthorizationResult.ALLOW
    )
    assert (
        authorization_policy.check(user2, org_a, read_permission)
        == AuthorizationResult.DENY
    )
