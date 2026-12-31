"""The Froggie Weather integration."""

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_ENTITY_ID, Platform
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers.entity_registry import EventEntityRegistryUpdatedData
from homeassistant.helpers.event import async_track_entity_registry_updated_event

PLATFORMS = [Platform.IMAGE, Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Froggie Weather from a config entry."""

    @callback
    def follow_rename(event: Event[EventEntityRegistryUpdatedData]) -> None:
        """Keep following the weather entity after its entity ID changes."""
        data = event.data
        if data["action"] == "update" and "entity_id" in data["changes"]:
            hass.config_entries.async_update_entry(
                entry, data={**entry.data, CONF_ENTITY_ID: data["entity_id"]}
            )
            hass.config_entries.async_schedule_reload(entry.entry_id)

    entry.async_on_unload(
        async_track_entity_registry_updated_event(
            hass, entry.data[CONF_ENTITY_ID], follow_rename
        )
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
