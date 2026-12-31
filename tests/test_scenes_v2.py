"""Tests for the rules that match the new scenes to the weather."""

import pytest

from custom_components.froggie_weather.scenes_v2 import (
    DAY_GROUPS,
    IMAGE_URL,
    NIGHT_GROUPS,
    SCENES,
    scene_urls,
)

TEMPERATURES = (None, 40, 20, 5, -5, -20)


def numbers(
    condition: str, *, is_day: bool = True, temperature: float | None = 20
) -> list[int]:
    """Return the numbers of the scenes that fit the weather."""
    prefix = IMAGE_URL.split("{scene}", maxsplit=1)[0]
    return [
        int(url.removeprefix(prefix).split("_")[0])
        for url in scene_urls(condition, is_day=is_day, temperature=temperature)
    ]


def test_every_scene_is_in_use() -> None:
    """Some weather leads to every scene, however irregular its name is."""
    used = {
        url
        for groups, is_day in ((DAY_GROUPS, True), (NIGHT_GROUPS, False))
        for condition in groups
        for temperature in TEMPERATURES
        for url in scene_urls(condition, is_day=is_day, temperature=temperature)
    }
    assert used == {IMAGE_URL.format(scene=scene) for scene in SCENES}


@pytest.mark.parametrize("is_day", [True, False])
@pytest.mark.parametrize("temperature", TEMPERATURES)
def test_every_condition_has_a_scene(is_day: bool, temperature: float | None) -> None:
    """No temperature leaves a condition with the fallback picture."""
    assert DAY_GROUPS.keys() == NIGHT_GROUPS.keys()
    fallback = scene_urls("exceptional", is_day=is_day, temperature=temperature)
    for condition in DAY_GROUPS:
        # The fallback is borrowed from the cloudy weather with extreme temperatures.
        borrowed = condition == "cloudy" and temperature in (40, -20)
        urls = scene_urls(condition, is_day=is_day, temperature=temperature)
        assert (urls == fallback) == borrowed


@pytest.mark.parametrize(
    ("temperature", "expected"),
    [
        (None, [113, 114, 115]),
        (35, [122]),
        (34.9, [113, 114, 115]),
        (10.1, [113, 114, 115]),
        (10, [116, 117, 118]),
        (0.1, [116, 117, 118]),
        (0, [120]),
        (-14.9, [120]),
        (-15, [122]),
    ],
)
def test_temperature_levels(temperature: float | None, expected: list[int]) -> None:
    """The temperature picks the clothes, or keeps the frog at home."""
    assert numbers("cloudy", temperature=temperature) == expected


def test_closest_level_stands_in_for_a_missing_one() -> None:
    """Snow has no cold scenes, rain no freezing ones and hail only those."""
    assert numbers("snowy", temperature=-5) == numbers("snowy", temperature=20)
    assert numbers("pouring", temperature=-5) == numbers("pouring", temperature=5)
    assert numbers("hail", temperature=20) == [200]


def test_night() -> None:
    """The night has its own scenes, also when a sunny state outlives the sunset."""
    assert numbers("cloudy", is_day=False) == [284, 285, 287]
    assert numbers("sunny", is_day=False) == numbers("clear-night", is_day=True)
