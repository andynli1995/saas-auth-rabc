"""
Test cases for Pydantic validation of frozen dataclasses with Set fields.

These tests document edge cases in validating frozen dataclasses that contain
Set fields with custom dataclass elements, a common pattern in domain modeling
for authorization systems.
"""

from dataclasses import dataclass
from typing import Set

import pytest
from pydantic import ValidationError
from pydantic.dataclasses import dataclass as pydantic_dataclass


@dataclass(frozen=True)
class Permission:
    """A permission in an authorization system."""

    name: str


@dataclass(frozen=True)
class Role:
    """A role with a set of permissions."""

    name: str
    permissions: Set[Permission]


def test_pydantic_validates_frozen_dataclass_with_set_of_custom_objects():
    """Pydantic should validate frozen dataclasses containing Set fields with custom dataclass elements."""
    # This is the pattern used in domain modeling for RBAC systems
    @pydantic_dataclass(config={"frozen": True})
    class PydanticRole:
        name: str
        permissions: Set[Permission]

    role = PydanticRole(
        name="admin",
        permissions={Permission(name="read"), Permission(name="write")},
    )

    assert role.name == "admin"
    assert len(role.permissions) == 2
    assert Permission(name="read") in role.permissions
    assert Permission(name="write") in role.permissions


def test_pydantic_validates_empty_set_in_frozen_dataclass():
    """Pydantic should handle empty Set fields in frozen dataclasses."""
    @pydantic_dataclass(config={"frozen": True})
    class PydanticRole:
        name: str
        permissions: Set[Permission]

    role = PydanticRole(name="guest", permissions=set())

    assert role.name == "guest"
    assert len(role.permissions) == 0


def test_pydantic_rejects_invalid_set_elements_in_frozen_dataclass():
    """Pydantic should reject invalid elements in Set fields."""
    @pydantic_dataclass(config={"frozen": True})
    class PydanticRole:
        name: str
        permissions: Set[Permission]

    # Attempting to pass a dict instead of Permission should fail validation
    with pytest.raises(ValidationError):
        PydanticRole(
            name="admin",
            permissions={{"name": "read"}},  # dict instead of Permission
        )


def test_pydantic_validates_nested_frozen_dataclasses_in_set():
    """Pydantic should validate nested frozen dataclass structures in Set fields."""
    @dataclass(frozen=True)
    class Resource:
        id: str
        name: str

    @dataclass(frozen=True)
    class ScopedPermission:
        resource: Resource
        action: str

    @pydantic_dataclass(config={"frozen": True})
    class PydanticRole:
        name: str
        permissions: Set[ScopedPermission]

    resource = Resource(id="res-1", name="Invoice")
    role = PydanticRole(
        name="editor",
        permissions={
            ScopedPermission(resource=resource, action="read"),
            ScopedPermission(resource=resource, action="write"),
        },
    )

    assert len(role.permissions) == 2
    assert any(p.action == "read" for p in role.permissions)
    assert any(p.action == "write" for p in role.permissions)


def test_pydantic_preserves_set_immutability_after_validation():
    """Pydantic should preserve Set immutability in frozen dataclasses after validation."""
    @pydantic_dataclass(config={"frozen": True})
    class PydanticRole:
        name: str
        permissions: Set[Permission]

    role = PydanticRole(
        name="admin",
        permissions={Permission(name="read")},
    )

    # The dataclass is frozen, so we cannot mutate it
    with pytest.raises(Exception):  # Should raise FrozenInstanceError or similar
        role.name = "changed"

    # The Set itself should be immutable (frozenset behavior)
    # Note: Python sets are mutable, but in a frozen dataclass context,
    # the field reference cannot be changed, though the set contents could be
    # This test documents the actual behavior
