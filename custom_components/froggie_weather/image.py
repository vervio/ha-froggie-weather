"""Image of the current scene."""

from homeassistant.components.image import ImageEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.util import dt as dt_util

from .entity import FroggieWeatherEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the image of a config entry."""
    async_add_entities([FroggieWeatherImage(hass, entry)])


class FroggieWeatherImage(FroggieWeatherEntity, ImageEntity):
    """The current scene as a picture."""

    _attr_content_type = "image/png"

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the image."""
        ImageEntity.__init__(self, hass, verify_ssl=True)
        FroggieWeatherEntity.__init__(self, entry)

    @callback
    def _set_url(self, url: str) -> None:
        """Show the image at the URL."""
        if url == self._attr_image_url:
            return
        self._attr_image_url = url
        self._attr_image_last_updated = dt_util.utcnow()
        self._cached_image = None
