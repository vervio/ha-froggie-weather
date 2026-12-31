"""The choice of a froggie scene hosted by Google."""

from datetime import date
from random import Random
from typing import Final

from . import scenes_v1, scenes_v2

STYLES: Final = {"v1": scenes_v1.scene_urls, "v2": scenes_v2.scene_urls}
FALLBACK_URL: Final = (
    "https://ssl.gstatic.com/weather/froggie/l/00-neutral-fallback_4x.png"
)


def scene_url(
    condition: str, *, style: str, is_day: bool, temperature: float | None, day: date
) -> str:
    """Return the image URL for the weather, the same one all day long.

    The temperature is in °C. Seeding the choice with the date keeps the picture
    stable across updates and restarts, and equal for every entity that shows it.
    """
    urls = STYLES[style](condition, is_day=is_day, temperature=temperature)
    return Random(f"{day.isoformat()} {condition}").choice(urls or (FALLBACK_URL,))
