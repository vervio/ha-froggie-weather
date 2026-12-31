"""Tests for the config flow."""

from homeassistant.config_entries import SOURCE_USER
from homeassistant.const import CONF_ENTITY_ID
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.froggie_weather.const import CONF_STYLE, DOMAIN

from .conftest import SOURCE


async def test_user_flow(hass: HomeAssistant) -> None:
    """The user picks a weather entity and gets an entry named after it."""
    hass.states.async_set(SOURCE, "cloudy", {"friendly_name": "Home sweet home"})

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v1"}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Home sweet home"
    assert result["data"] == {CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v1"}


async def test_user_flow_rejects_a_duplicate(
    hass: HomeAssistant, entry: MockConfigEntry
) -> None:
    """A weather entity gets only one frog, whatever the style."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": SOURCE_USER},
        data={CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v1"},
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"


async def test_reconfigure(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """The entry can switch to another weather entity."""
    hass.states.async_set("weather.cabin", "snowy", {"friendly_name": "Cabin"})

    result = await entry.start_reconfigure_flow(hass)
    assert result["type"] is FlowResultType.FORM

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_ENTITY_ID: "weather.cabin"}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    assert entry.title == "Cabin"
    assert entry.data == {CONF_ENTITY_ID: "weather.cabin", CONF_STYLE: "v2"}


async def test_reconfigure_only_the_style(
    hass: HomeAssistant, entry: MockConfigEntry
) -> None:
    """The style can change while the weather entity stays."""
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v1"}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    assert entry.data == {CONF_ENTITY_ID: SOURCE, CONF_STYLE: "v1"}
