"""The classic scenes (v1) and the rules that match them to the weather."""

from typing import Final

from homeassistant.components.weather import (
    ATTR_CONDITION_CLEAR_NIGHT,
    ATTR_CONDITION_CLOUDY,
    ATTR_CONDITION_FOG,
    ATTR_CONDITION_HAIL,
    ATTR_CONDITION_LIGHTNING,
    ATTR_CONDITION_LIGHTNING_RAINY,
    ATTR_CONDITION_PARTLYCLOUDY,
    ATTR_CONDITION_POURING,
    ATTR_CONDITION_RAINY,
    ATTR_CONDITION_SNOWY,
    ATTR_CONDITION_SNOWY_RAINY,
    ATTR_CONDITION_SUNNY,
    ATTR_CONDITION_WINDY,
    ATTR_CONDITION_WINDY_VARIANT,
)

from .const import COLD_MAX, FREEZING_MAX

IMAGE_URL: Final = "https://ssl.gstatic.com/weather/froggie/l/{scene}_4x.png"
FALLBACK_SCENE: Final = "00-neutral-fallback"
FREEZING_SUFFIX: Final = "_f"
COLD_SUFFIX: Final = "_c"

# The only scenes Google also published with the cold and freezing suffixes.
SCENES_WITH_WARM_CLOTHES: Final = frozenset(
    {
        "01-sunny-citypark-sunbathing",
        "01-sunny-field-kite",
        "01-sunny-home-laundry",
        "03-partly-cloudy-day-citypark-ukelele",
        "03-partly-cloudy-day-field-biking",
        "03-partly-cloudy-day-field-hiking",
        "03-partly-cloudy-day-orchard-butterflies",
        "04-mostly-cloudy-day-hills-painting",
        "04-mostly-cloudy-day-home-flowers",
        "04-mostly-cloudy-day-orchard-treeswing",
    }
)

_CLEAR_NIGHT: Final = (
    "05-clear-creek-stars",
    "05-clear-field-lanterns",
    "05-clear-hills-camping",
    "05-clear-hills-telescope",
    "05-clear-home-lounging",
    "05-clear-orchard-fireflies",
    "06-mostly-clear-creek-stars",
    "06-mostly-clear-field-lanterns",
    "06-mostly-clear-hills-camping",
    "06-mostly-clear-hills-telescope",
    "06-mostly-clear-home-lounging",
    "06-mostly-clear-orchard-fireflies",
)
_MOSTLY_CLOUDY_NIGHT: Final = (
    "08-mostly-cloudy-night-creek-fireflies",
    "08-mostly-cloudy-night-field-fireflies",
    "08-mostly-cloudy-night-hills-smores",
    "08-mostly-cloudy-night-home-inside",
    "08-mostly-cloudy-night-orchard-eating",
)
_WINDY: Final = (
    "25-breezy-windy-creek-pinwheel",
    "25-breezy-windy-home-laundry",
)

# Scenes for the day, and for the night too unless NIGHT_SCENES has its own.
SCENES: Final[dict[str, tuple[str, ...]]] = {
    ATTR_CONDITION_CLEAR_NIGHT: _CLEAR_NIGHT,
    ATTR_CONDITION_CLOUDY: (
        "09-cloudy-hills-coffee",
        "09-cloudy-orchard-watching",
    ),
    ATTR_CONDITION_FOG: (
        "26-haze-fog-dust-smoke-bridge",
        "26-haze-fog-dust-smoke-busstop-waiting",
        "26-haze-fog-dust-smoke-fruit-stand",
        "26-haze-fog-dust-smoke-mountain",
        "26-haze-fog-dust-smoke-rooftop",
    ),
    ATTR_CONDITION_HAIL: (
        "19-mixed-rain-hail-rain-sleet-busstop-waiting",
        "19-mixed-rain-hail-rain-sleet-cafe-entering",
    ),
    ATTR_CONDITION_LIGHTNING: (
        "22-iso-thunderstorm-cafe-looking-outside",
        "22-iso-thunderstorms-home-inside",
    ),
    ATTR_CONDITION_LIGHTNING_RAINY: (
        "22-iso-thunderstorm-cafe-looking-outside",
        "24-strong-thunderstorms-home-inside",
    ),
    ATTR_CONDITION_PARTLYCLOUDY: (
        "03-partly-cloudy-day-beach-shells",
        "03-partly-cloudy-day-citypark-ukelele",
        "03-partly-cloudy-day-creek-feet",
        "03-partly-cloudy-day-field-biking",
        "03-partly-cloudy-day-field-hiking",
        "03-partly-cloudy-day-hills-painting",
        "03-partly-cloudy-day-hills-reading",
        "03-partly-cloudy-day-home-flowers",
        "03-partly-cloudy-day-orchard-butterflies",
        "03-partly-cloudy-day-orchard-treeswing",
        "04-mostly-cloudy-day-beach-shells",
        "04-mostly-cloudy-day-citypark-ukelele",
        "04-mostly-cloudy-day-creek-feet",
        "04-mostly-cloudy-day-field-biking",
        "04-mostly-cloudy-day-field-hiking",
        "04-mostly-cloudy-day-hills-painting",
        "04-mostly-cloudy-day-hills-reading",
        "04-mostly-cloudy-day-home-flowers",
        "04-mostly-cloudy-day-orchard-butterflies",
        "04-mostly-cloudy-day-orchard-treeswing",
    ),
    ATTR_CONDITION_POURING: (
        "12-heavy-rain-busstop-umbrella",
        "12-heavy-rain-creek-leaf",
    ),
    ATTR_CONDITION_RAINY: (
        "10-drizzle-creek-leaf",
        "10-drizzle-field-leaf",
        "10-drizzle-hills-umbrella",
        "10-drizzle-home-laundry",
        "11-rain-creek-leaf",
        "11-rain-hills-umbrella",
        "11-rain-home-laundry",
    ),
    ATTR_CONDITION_SNOWY: (
        "13-flurries-citypark-snowman",
        "13-flurries-creek-iceskating",
        "15-snow-showers-snow-citypark-snowman",
        "15-snow-showers-snow-creek-iceskating",
        "15-snow-showers-snow-home-shoveling",
        "16-blowing-snow-field-snowman",
        "17-heavy-snow-blizzard-home-inside",
        "17-heavy-snow-blizzard-home-shoveling",
    ),
    ATTR_CONDITION_SNOWY_RAINY: ("20-rain-snow-wintry-mix-citypark-snowman",),
    ATTR_CONDITION_SUNNY: (
        "01-sunny-beach-reading",
        "01-sunny-beach-sandcastle",
        "01-sunny-beach-sunscreen",
        "01-sunny-citypark-sunbathing",
        "01-sunny-creek-swimming",
        "01-sunny-field-kite",
        "01-sunny-hills-sunbathing",
        "01-sunny-home-laundry",
        "01-sunny-orchard-picking",
        "01-sunny-rooftop-pinacolada",
        "02-mostly-sunny-beach-reading",
        "02-mostly-sunny-beach-sandcastle",
        "02-mostly-sunny-beach-sunscreen",
        "02-mostly-sunny-citypark-picnic",
        "02-mostly-sunny-creek-swimming",
        "02-mostly-sunny-field-kite",
        "02-mostly-sunny-hills-sunbathing",
        "02-mostly-sunny-home-laundry",
        "02-mostly-sunny-orchard-picking",
        "02-mostly-sunny-rooftop-pinacolada",
    ),
    ATTR_CONDITION_WINDY: _WINDY,
    ATTR_CONDITION_WINDY_VARIANT: _WINDY,
}

NIGHT_SCENES: Final[dict[str, tuple[str, ...]]] = {
    ATTR_CONDITION_CLOUDY: ("09-cloudy-home-flowers", *_MOSTLY_CLOUDY_NIGHT),
    ATTR_CONDITION_FOG: (
        "26-haze-fog-dust-smoke-field-lantern",
        "26-haze-fog-dust-smoke-pier",
    ),
    ATTR_CONDITION_PARTLYCLOUDY: (
        "07-partly-cloudy-night-creek-fireflies",
        "07-partly-cloudy-night-field-fireflies",
        "07-partly-cloudy-night-hills-smores",
        "07-partly-cloudy-night-home-inside",
        "07-partly-cloudy-night-orchard-eating",
        *_MOSTLY_CLOUDY_NIGHT,
    ),
    ATTR_CONDITION_RAINY: (
        "10-drizzle-orchard-reading",
        "11-rain-home-inside",
    ),
    ATTR_CONDITION_SUNNY: _CLEAR_NIGHT,
}


def scene_urls(
    condition: str, *, is_day: bool, temperature: float | None
) -> tuple[str, ...]:
    """Return the image URLs of all scenes that fit the weather, at least one."""
    scenes = SCENES.get(condition, (FALLBACK_SCENE,))
    if not is_day:
        scenes = NIGHT_SCENES.get(condition, scenes)
    if suffix := _clothes_suffix(temperature):
        dressed = tuple(
            f"{scene}{suffix}" for scene in scenes if scene in SCENES_WITH_WARM_CLOTHES
        )
        scenes = dressed or scenes
    return tuple(IMAGE_URL.format(scene=scene) for scene in scenes)


def _clothes_suffix(temperature: float | None) -> str:
    """Return the file name suffix for the clothes that fit the temperature."""
    if temperature is None or temperature > COLD_MAX:
        return ""
    return COLD_SUFFIX if temperature > FREEZING_MAX else FREEZING_SUFFIX
