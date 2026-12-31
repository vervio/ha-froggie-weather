"""Fixtures for the Froggie Weather tests."""

import pytest
from homeassistant.const import CONF_ENTITY_ID
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.froggie_weather.const import CONF_STYLE, DOMAIN

SOURCE = "weather.home"


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Let Home Assistant load the integration from this repository."""


@pytest.fixture
def entry(hass: HomeAssistant) -> MockConfigEntry:
    """Return a config entry that follows the source entity."""
    entry = MockConfigEntry(
        domain=DOMAIN, title="Home", data={CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v2"}
    )
    entry.add_to_hass(hass)
    return entry
