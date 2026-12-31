"""Tests for the rules that match the classic scenes to the weather."""

import pytest

from custom_components.froggie_weather.scenes_v1 import (
    IMAGE_URL,
    NIGHT_SCENES,
    SCENES,
    SCENES_WITH_WARM_CLOTHES,
    scene_urls,
)


def scenes(
    condition: str, *, is_day: bool = True, temperature: float | None = 20
) -> set[str]:
    """Return the names of the scenes that fit the weather."""
    prefix, suffix = IMAGE_URL.split("{scene}")
    return {
        url.removeprefix(prefix).removesuffix(suffix)
        for url in scene_urls(condition, is_day=is_day, temperature=temperature)
    }


@pytest.mark.parametrize("condition", sorted(SCENES))
def test_day_and_night(condition: str) -> None:
    """The night has its own scenes only for some conditions."""
    assert scenes(condition) == set(SCENES[condition])
    assert scenes(condition, is_day=False) == set(
        NIGHT_SCENES.get(condition, SCENES[condition])
    )


@pytest.mark.parametrize(
    ("temperature", "suffix"),
    [(10.1, ""), (10, "_c"), (0.1, "_c"), (0, "_f"), (-15, "_f"), (None, "")],
)
def test_frog_dresses_for_the_temperature(
    temperature: float | None, suffix: str
) -> None:
    """In the cold only the scenes with warm clothes are used."""
    if suffix:
        dressed = SCENES_WITH_WARM_CLOTHES & set(SCENES["sunny"])
        expected = {f"{scene}{suffix}" for scene in dressed}
    else:
        expected = set(SCENES["sunny"])
    assert scenes("sunny", temperature=temperature) == expected


def test_cold_weather_without_warm_clothes_keeps_the_scenes() -> None:
    """A condition without dressed variants is not affected by the cold."""
    assert scenes("snowy", temperature=-5) == set(SCENES["snowy"])


def test_dressed_scenes_are_in_use() -> None:
    """Every scene with warm clothes belongs to a condition."""
    used = {scene for scenes in SCENES.values() for scene in scenes}
    assert used >= SCENES_WITH_WARM_CLOTHES
