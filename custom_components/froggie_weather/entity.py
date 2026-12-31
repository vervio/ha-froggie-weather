"""Base entity for the Froggie Weather integration."""

from abc import abstractmethod
from typing import Any

from homeassistant.components.weather.const import (
    ATTR_WEATHER_TEMPERATURE,
    ATTR_WEATHER_TEMPERATURE_UNIT,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    CONF_ENTITY_ID,
    STATE_UNAVAILABLE,
    STATE_UNKNOWN,
    UnitOfTemperature,
)
from homeassistant.core import State, callback
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.event import (
    async_track_state_change_event,
    async_track_sunrise,
    async_track_sunset,
    async_track_time_change,
)
from homeassistant.helpers.sun import is_up
from homeassistant.util import dt as dt_util
from homeassistant.util.unit_conversion import TemperatureConverter

from .const import CONF_STYLE, DEFAULT_STYLE, DOMAIN
from .scenes import scene_url


class FroggieWeatherEntity(Entity):
    """An entity that shows the scene for the weather of its source entity."""

    _attr_has_entity_name = True
    _attr_name = None
    _attr_should_poll = False

    def __init__(self, entry: ConfigEntry) -> None:
        """Initialize the entity."""
        self._source_entity_id: str = entry.data[CONF_ENTITY_ID]
        self._style: str = entry.data.get(CONF_STYLE, DEFAULT_STYLE)
        self._attr_unique_id = entry.entry_id
        self._attr_device_info = DeviceInfo(
            entry_type=DeviceEntryType.SERVICE,
            identifiers={(DOMAIN, entry.entry_id)},
            name="Froggie Weather",
        )

    async def async_added_to_hass(self) -> None:
        """Follow the weather, the sun and the date, which all change the scene."""
        await super().async_added_to_hass()

        @callback
        def refresh(*_: Any) -> None:
            self._update_scene()
            self.async_write_ha_state()

        self.async_on_remove(
            async_track_state_change_event(self.hass, self._source_entity_id, refresh)
        )
        self.async_on_remove(async_track_sunrise(self.hass, refresh))
        self.async_on_remove(async_track_sunset(self.hass, refresh))
        self.async_on_remove(
            async_track_time_change(self.hass, refresh, hour=0, minute=0, second=0)
        )
        self._update_scene()

    @callback
    def _update_scene(self) -> None:
        """Pick the scene for the current state of the source entity."""
        source = self.hass.states.get(self._source_entity_id)
        if source is None or source.state in (STATE_UNAVAILABLE, STATE_UNKNOWN):
            self._attr_available = False
            return
        self._attr_available = True
        self._set_url(
            scene_url(
                source.state,
                style=self._style,
                is_day=is_up(self.hass),
                temperature=_temperature_in_celsius(source),
                day=dt_util.now().date(),
            )
        )

    @callback
    @abstractmethod
    def _set_url(self, url: str) -> None:
        """Show the image at the URL."""


def _temperature_in_celsius(source: State) -> float | None:
    """Return the temperature of a weather entity, if it has one."""
    temperature: float | None = source.attributes.get(ATTR_WEATHER_TEMPERATURE)
    if temperature is None:
        return None
    unit = source.attributes.get(
        ATTR_WEATHER_TEMPERATURE_UNIT, UnitOfTemperature.CELSIUS
    )
    return TemperatureConverter.convert(temperature, unit, UnitOfTemperature.CELSIUS)
