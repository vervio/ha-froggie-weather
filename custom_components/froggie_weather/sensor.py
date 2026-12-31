"""Sensor with the URL of the current scene."""

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .entity import FroggieWeatherEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the sensor of a config entry."""
    async_add_entities([FroggieWeatherSensor(entry)])


class FroggieWeatherSensor(FroggieWeatherEntity, SensorEntity):
    """The URL of the current scene as a state."""

    @callback
    def _set_url(self, url: str) -> None:
        """Show the image at the URL."""
        self._attr_native_value = url
        self._attr_entity_picture = url
