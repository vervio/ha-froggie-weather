"""Tests for the choice of a scene."""

from datetime import date, timedelta

import pytest
from homeassistant.components import weather

from custom_components.froggie_weather.scenes import FALLBACK_URL, STYLES, scene_url

DAY = date(2026, 12, 31)
CONDITIONS = {
    value for name, value in vars(weather).items() if name.startswith("ATTR_CONDITION_")
} - {weather.ATTR_CONDITION_CLASS}

pytestmark = pytest.mark.parametrize("style", sorted(STYLES))


def urls_over_a_year(condition: str, style: str) -> set[str]:
    """Return every picture shown for the weather in the course of a year."""
    return {
        scene_url(
            condition,
            style=style,
            is_day=True,
            temperature=20,
            day=DAY + timedelta(days=offset),
        )
        for offset in range(365)
    }


@pytest.mark.parametrize("condition", sorted(CONDITIONS - {"exceptional"}))
def test_all_scenes_get_their_turn(condition: str, style: str) -> None:
    """Every condition has scenes, and each of them shows up."""
    scenes = STYLES[style](condition, is_day=True, temperature=20)
    assert urls_over_a_year(condition, style) == set(scenes)


def test_scene_is_stable_during_the_day(style: str) -> None:
    """The same weather keeps the same picture until the next day."""
    urls = {
        scene_url("sunny", style=style, is_day=True, temperature=temperature, day=DAY)
        for temperature in (11, 20, 30)
    }
    assert len(urls) == 1


@pytest.mark.parametrize("condition", ["exceptional", "raining-frogs"])
def test_unmapped_condition_uses_the_fallback(condition: str, style: str) -> None:
    """A condition without a scene shows the neutral picture."""
    assert urls_over_a_year(condition, style) == {FALLBACK_URL}
