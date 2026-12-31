"""Tests for the sensor and the image."""

from datetime import datetime, timedelta
from http import HTTPStatus

import pytest
import respx
from freezegun.api import FrozenDateTimeFactory
from homeassistant.const import ATTR_ENTITY_PICTURE, CONF_ENTITY_ID, STATE_UNAVAILABLE
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.sun import get_astral_event_next
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
)
from pytest_homeassistant_custom_component.typing import ClientSessionGenerator

from custom_components.froggie_weather.const import CONF_STYLE
from custom_components.froggie_weather.scenes import scene_url

from .conftest import SOURCE

SENSOR = "sensor.froggie_weather"
IMAGE = "image.froggie_weather"
NOON = datetime(2026, 6, 15, 12, tzinfo=dt_util.get_time_zone("Europe/Warsaw"))


@pytest.fixture(autouse=True)
async def warsaw_at_noon(hass: HomeAssistant, freezer: FrozenDateTimeFactory) -> None:
    """Start every test at noon in Warsaw."""
    await hass.config.async_update(
        latitude=52.23, longitude=21.01, time_zone="Europe/Warsaw"
    )
    freezer.move_to(NOON)


async def setup(
    hass: HomeAssistant, entry: MockConfigEntry, condition: str, **attributes: object
) -> None:
    """Set the weather and set up the integration."""
    hass.states.async_set(SOURCE, condition, attributes)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


def expected(
    condition: str,
    *,
    style: str = "v2",
    is_day: bool = True,
    temperature: float | None = None,
) -> str:
    """Return the URL for the weather on the current local date."""
    return scene_url(
        condition,
        style=style,
        is_day=is_day,
        temperature=temperature,
        day=dt_util.now().date(),
    )


async def test_sensor_follows_the_weather(
    hass: HomeAssistant, entry: MockConfigEntry
) -> None:
    """The state and the entity picture are the URL of the scene."""
    await setup(hass, entry, "rainy")
    state = hass.states.get(SENSOR)
    assert state.state == expected("rainy")
    assert state.attributes[ATTR_ENTITY_PICTURE] == expected("rainy")

    hass.states.async_set(SOURCE, "snowy")
    await hass.async_block_till_done()
    assert hass.states.get(SENSOR).state == expected("snowy")


@pytest.mark.parametrize(
    ("data", "style"),
    [({CONF_STYLE: "v1"}, "v1"), ({CONF_STYLE: "v2"}, "v2"), ({}, "v2")],
)
async def test_style(
    hass: HomeAssistant, entry: MockConfigEntry, data: dict[str, str], style: str
) -> None:
    """The entry decides about the style; one without a style gets the new frog."""
    hass.config_entries.async_update_entry(entry, data={CONF_ENTITY_ID: SOURCE, **data})
    await setup(hass, entry, "rainy")
    assert hass.states.get(SENSOR).state == expected("rainy", style=style)


@pytest.mark.parametrize(
    ("temperature", "unit", "celsius"), [(-3, "°C", -3), (41, "°F", 5), (68, "°F", 20)]
)
async def test_temperature_units(
    hass: HomeAssistant,
    entry: MockConfigEntry,
    temperature: float,
    unit: str,
    celsius: float,
) -> None:
    """The frog dresses for the temperature in any unit."""
    await setup(hass, entry, "sunny", temperature=temperature, temperature_unit=unit)
    assert hass.states.get(SENSOR).state == expected("sunny", temperature=celsius)


@pytest.mark.parametrize(("event", "is_day"), [("sunset", False), ("sunrise", True)])
async def test_scene_changes_with_the_sun(
    hass: HomeAssistant,
    entry: MockConfigEntry,
    freezer: FrozenDateTimeFactory,
    event: str,
    is_day: bool,
) -> None:
    """Sunrise and sunset change the scene without a weather update."""
    moment = get_astral_event_next(hass, event)
    freezer.move_to(moment - timedelta(minutes=1))
    await setup(hass, entry, "partlycloudy")
    assert hass.states.get(SENSOR).state == expected("partlycloudy", is_day=not is_day)

    freezer.move_to(moment)
    async_fire_time_changed(hass, moment)
    await hass.async_block_till_done()
    assert hass.states.get(SENSOR).state == expected("partlycloudy", is_day=is_day)


async def test_scene_changes_at_midnight(
    hass: HomeAssistant, entry: MockConfigEntry, freezer: FrozenDateTimeFactory
) -> None:
    """A new day brings a new pick even when the weather stays the same."""
    seen = set()
    await setup(hass, entry, "clear-night")
    for day in range(1, 8):
        midnight = NOON.replace(hour=0) + timedelta(days=day)
        freezer.move_to(midnight)
        async_fire_time_changed(hass, midnight)
        await hass.async_block_till_done()
        assert hass.states.get(SENSOR).state == expected("clear-night", is_day=False)
        seen.add(hass.states.get(SENSOR).state)
    assert len(seen) > 1


@pytest.mark.parametrize("state", ["unavailable", "unknown", None])
async def test_unavailable_with_the_source(
    hass: HomeAssistant, entry: MockConfigEntry, state: str | None
) -> None:
    """Both entities are unavailable while there is no weather, then recover."""
    if state is None:
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
    else:
        await setup(hass, entry, state)
    assert hass.states.get(SENSOR).state == STATE_UNAVAILABLE
    assert hass.states.get(IMAGE).state == STATE_UNAVAILABLE

    hass.states.async_set(SOURCE, "fog")
    await hass.async_block_till_done()
    assert hass.states.get(SENSOR).state == expected("fog")
    assert hass.states.get(IMAGE).state != STATE_UNAVAILABLE


@respx.mock
async def test_image_serves_the_scene(
    hass: HomeAssistant, entry: MockConfigEntry, hass_client: ClientSessionGenerator
) -> None:
    """The image proxies the current scene and drops the previous one."""
    for condition in ("rainy", "snowy"):
        respx.get(expected(condition)).respond(
            HTTPStatus.OK, content=condition.encode(), content_type="image/png"
        )
    await setup(hass, entry, "rainy")
    client = await hass_client()

    response = await client.get(f"/api/image_proxy/{IMAGE}")
    assert response.status == HTTPStatus.OK
    assert response.content_type == "image/png"
    assert await response.read() == b"rainy"

    hass.states.async_set(SOURCE, "snowy")
    await hass.async_block_till_done()
    response = await client.get(f"/api/image_proxy/{IMAGE}")
    assert await response.read() == b"snowy"


async def test_image_keeps_its_timestamp_while_the_scene_stays(
    hass: HomeAssistant, entry: MockConfigEntry, freezer: FrozenDateTimeFactory
) -> None:
    """A weather update that keeps the scene does not look like a new image."""
    await setup(hass, entry, "rainy", humidity=80)
    before = hass.states.get(IMAGE).state

    freezer.tick(timedelta(minutes=10))
    hass.states.async_set(SOURCE, "rainy", {"humidity": 90})
    await hass.async_block_till_done()
    assert hass.states.get(IMAGE).state == before


async def test_follows_a_renamed_source(
    hass: HomeAssistant, entry: MockConfigEntry, entity_registry: er.EntityRegistry
) -> None:
    """Renaming the weather entity does not lose the frog."""
    entity_registry.async_get_or_create(
        "weather", "test", "home", suggested_object_id="home"
    )
    await setup(hass, entry, "rainy")

    entity_registry.async_update_entity(SOURCE, new_entity_id="weather.garden")
    await hass.async_block_till_done()
    hass.states.async_set("weather.garden", "snowy")
    await hass.async_block_till_done()
    assert entry.data == {CONF_ENTITY_ID: "weather.garden", CONF_STYLE: "v2"}
    assert hass.states.get(SENSOR).state == expected("snowy")


async def test_unload(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """Unloading the entry stops both entities."""
    await setup(hass, entry, "rainy")
    assert await hass.config_entries.async_unload(entry.entry_id)
    assert hass.states.get(SENSOR).state == STATE_UNAVAILABLE
    assert hass.states.get(IMAGE).state == STATE_UNAVAILABLE
