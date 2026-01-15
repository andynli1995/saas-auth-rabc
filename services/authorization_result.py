"""Authorization result types."""

from enum import Enum


class AuthorizationResult(Enum):
    """Result of an authorization check."""

    ALLOW = "allow"
    DENY = "deny"
