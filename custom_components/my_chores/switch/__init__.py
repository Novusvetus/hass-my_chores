"""Switch platform for my_chores."""

from typing import TYPE_CHECKING

from .example_switch import ENTITY_DESCRIPTIONS, MyChoresSwitch

# Acts on the device: the coordinator does not limit outbound calls.
PARALLEL_UPDATES = 1

if TYPE_CHECKING:
    from custom_components.my_chores.data import MyChoresConfigEntry
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MyChoresConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the switch platform."""
    async_add_entities(
        MyChoresSwitch(entry.runtime_data.coordinator, description) for description in ENTITY_DESCRIPTIONS
    )
