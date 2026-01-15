# saas-auth-rbac

A demonstration of organization-scoped role-based access control for multi-tenant SaaS applications.

This repository models and enforces access control the way a real SaaS product does: with explicit domain modeling, organization boundaries, role and permission separation, and policy-based authorization checks.

## Purpose

This is not a tutorial, authentication framework, or enterprise IAM system. It is a reference implementation showing how to design clear, correct, and maintainable authorization for SaaS applications.

## Architecture

- Domain logic lives in `domain/`
- Authorization logic lives in `services/`
- API layer is thin and delegates to services
- Policies are explicit and testable

## Design Principles

### Explicit Denial

Authorization checks return explicit `ALLOW` or `DENY` results. There is no implicit permission. If a user is not a member of an organization, access is denied. If a user's role lacks a permission, access is denied.

### Organization Boundaries

Every authorization check is scoped to an organization. Users cannot access resources in organizations they are not members of, regardless of their role in other organizations.

### Role and Permission Separation

Roles are collections of permissions. Permissions are atomic actions. This separation allows for flexible role definitions while maintaining clear permission semantics.

### Policy-Based Evaluation

Authorization logic is centralized in policy classes. Routes and business logic do not contain permission checks. This makes authorization rules testable and auditable.

## Usage

### Running the API

```bash
uvicorn api.main:app --reload
```

### Checking Permissions

```bash
curl -H "X-User-Id: user-1" \
  "http://localhost:8000/organizations/org-a/check?permission=read"
```

### Running Tests

```bash
pytest
```

## Tradeoffs

### In-Memory Persistence

The `MembershipRepository` uses in-memory storage. In production, this would be replaced with a database. The repository interface isolates this concern, making the swap straightforward.

**Tradeoff**: Simple for demonstration, but not suitable for production without persistence.

### No Permission Inheritance

Permissions are flat. There is no concept of permission hierarchies or inheritance. Each permission must be explicitly granted.

**Tradeoff**: Simpler to reason about, but may require more verbose role definitions.

### Synchronous Evaluation

All authorization checks are synchronous. There is no caching or async optimization.

**Tradeoff**: Predictable behavior, but may not scale to high-throughput scenarios without optimization.

### No Audit Trail

Authorization decisions are not logged. In production, you would want to log all authorization checks for security auditing.

**Tradeoff**: Keeps the implementation focused, but lacks observability.

## Failure Modes

### Missing Membership

If a user is not a member of an organization, all permission checks for that organization will return `DENY`. This is the correct behavior, but it means users must be explicitly added to organizations.

**Mitigation**: Ensure membership creation is part of your onboarding flow.

### Role Changes Not Reflected

If a user's role is changed in the repository, existing authorization checks will immediately reflect the change. However, if you cache authorization results, you must invalidate the cache.

**Mitigation**: Use short-lived caches or cache invalidation strategies.

### Cross-Organization Leakage

The policy explicitly checks organization membership. However, if you pass the wrong organization ID to a check, you may grant or deny access incorrectly.

**Mitigation**: Always derive the organization ID from the resource being accessed, never from user input.

### Permission Name Typos

Permission names are strings. A typo in a permission name will result in a denial, even if the user should have access.

**Mitigation**: Use constants or enums for permission names, and validate them at startup.

## Non-Goals

- OAuth or SSO integration
- External authentication providers
- Complex permission inheritance
- Audit logging
- Performance optimization
- Permission caching
- Role hierarchies
- Dynamic permission assignment

## Testing Philosophy

Tests focus on denial paths. Most tests verify that access is correctly denied in various scenarios:
- Users without memberships
- Users with wrong permissions
- Cross-organization access attempts
- Role changes

This reflects the security-first mindset: it's more important to prevent unauthorized access than to verify authorized access works.
