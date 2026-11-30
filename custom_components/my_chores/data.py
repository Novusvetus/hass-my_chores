"""
Runtime data types for my_chores.

Access pattern: entry.runtime_data.client / entry.runtime_data.coordinator
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import MyChoresApiClient
    from .coordinator import MyChoresDataUpdateCoordinator


type MyChoresConfigEntry = ConfigEntry[MyChoresData]


@dataclass
class MyChoresData:
    """Runtime data stored on the config entry after a successful setup."""

    client: MyChoresApiClient
    coordinator: MyChoresDataUpdateCoordinator
    integration: Integration
