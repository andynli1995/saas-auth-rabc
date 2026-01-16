# Pydantic Contribution: Validation of Frozen Dataclasses with Set Fields

## Issue

When using Pydantic to validate frozen dataclasses containing `Set` fields with custom dataclass elements, there are edge cases around validation behavior that should be documented and tested.

## Context

In domain modeling for authorization systems, it's common to have:
- Frozen dataclasses for immutability
- Set fields containing other dataclass instances (e.g., `Role.permissions: Set[Permission]`)
- Nested validation requirements

## Contribution

This contribution adds test cases for edge cases in validating frozen dataclasses with Set fields containing custom objects.

## Why This Matters

In real SaaS systems, domain models often use:
- Frozen dataclasses to prevent accidental mutation
- Set collections for many-to-many relationships (roles → permissions)
- Custom objects within collections

Understanding validation behavior for these patterns is critical for correctness.

## What This Addresses

- Validation of Set fields with custom dataclass elements
- Frozen dataclass validation with nested immutable collections
- Edge cases around empty sets and validation

## What This Does Not Address

- Performance optimization
- Serialization behavior
- Field aliases or validators
