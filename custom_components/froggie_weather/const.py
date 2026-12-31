"""Constants for the Froggie Weather integration."""

from typing import Final

DOMAIN: Final = "froggie_weather"

CONF_STYLE: Final = "style"
DEFAULT_STYLE: Final = "v2"

# Upper temperature bounds, in °C, of the warmer clothes the frog can wear.
FREEZING_MAX: Final = 0
COLD_MAX: Final = 10
