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

## Non-Goals

- OAuth or SSO integration
- External authentication providers
- Complex permission inheritance
- Audit logging
- Performance optimization
