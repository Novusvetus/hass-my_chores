"""
API package for my_chores.

Exception hierarchy:
    MyChoresApiClientError (base)
    ├── MyChoresApiClientCommunicationError (network/timeout)
    │   └── MyChoresApiClientRateLimitError (429, carries retry_after)
    └── MyChoresApiClientAuthenticationError (401/403)

The coordinator maps them onto ConfigEntryAuthFailed and UpdateFailed; nothing else
in the integration imports this package.
"""

from .client import (
    FAN_SPEEDS,
    MyChoresApiClient,
    MyChoresApiClientAuthenticationError,
    MyChoresApiClientCommunicationError,
    MyChoresApiClientError,
    MyChoresApiClientRateLimitError,
)

__all__ = [
    "FAN_SPEEDS",
    "MyChoresApiClient",
    "MyChoresApiClientAuthenticationError",
    "MyChoresApiClientCommunicationError",
    "MyChoresApiClientError",
    "MyChoresApiClientRateLimitError",
]
