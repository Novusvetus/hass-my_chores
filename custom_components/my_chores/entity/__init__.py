"""
Entity package for my_chores.

Architecture:
    All platform entities inherit from (PlatformEntity, MyChoresEntity).
    MRO order matters — platform-specific class first, then the integration base.
    Entities read data from coordinator.data and NEVER call the API client directly.
    Unique IDs follow the pattern: {entry_id}_{description.key}

See entity/base.py for the MyChoresEntity base class.
"""

from .base import MyChoresEntity

__all__ = ["MyChoresEntity"]
