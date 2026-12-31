"""The new scenes (v2) and the rules that match them to the weather."""

from collections import defaultdict
from collections.abc import Iterable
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

IMAGE_URL: Final = "https://ssl.gstatic.com/weather/froggie/v2/mobile/sm_l/{scene}.png"

# Google has no neutral scene in this style. The frog at home under a cloudy sky
# comes closest to one.
DAY_FALLBACK_SCENE: Final = "122_Cloudy_Day_Extreme_InsideFroggysHome"
NIGHT_FALLBACK_SCENE: Final = "293_Cloudy_Night_Extreme_InsideFroggysHome"

# Bounds, in °C, of the weather in which the frog stays at home. Google does not
# publish the temperatures behind the levels, so all the bounds are our choice.
EXTREME_COLD_MAX: Final = -15
EXTREME_HEAT_MIN: Final = 35

LEVELS: Final = ("Default", "Cold", "Freezing", "Extreme")

# Groups of scenes for the day and for the night. Google has no night scenes for
# hail and wind, so the closest weather stands in for them.
DAY_GROUPS: Final[dict[str, tuple[str, ...]]] = {
    ATTR_CONDITION_CLEAR_NIGHT: ("Clear-Night", "Mostly-Clear-Night"),
    ATTR_CONDITION_CLOUDY: ("Cloudy-Day",),
    ATTR_CONDITION_FOG: ("Haze-Fog-Dust-Smoke-Day",),
    ATTR_CONDITION_HAIL: ("Rain-Hail-Sleet-Day",),
    ATTR_CONDITION_LIGHTNING: ("Thunderstorms-Day",),
    ATTR_CONDITION_LIGHTNING_RAINY: ("Thunderstorms-Day",),
    ATTR_CONDITION_PARTLYCLOUDY: ("Partly-Cloudy-Day", "Mostly-Cloudy-Day"),
    ATTR_CONDITION_POURING: ("Med-Heavy-Rain-Day",),
    ATTR_CONDITION_RAINY: ("Light-Rain-Day",),
    ATTR_CONDITION_SNOWY: ("Light-Snow-Day", "Med-Heavy-Snow-Day", "Snow-And-Wind-Day"),
    ATTR_CONDITION_SNOWY_RAINY: ("Rain-And-Snow-Mix-Day",),
    ATTR_CONDITION_SUNNY: ("Sunny-Day", "Mostly-Sunny-Day"),
    ATTR_CONDITION_WINDY: ("Windy-Breezy-Day",),
    ATTR_CONDITION_WINDY_VARIANT: ("Windy-Breezy-Day",),
}
NIGHT_GROUPS: Final[dict[str, tuple[str, ...]]] = {
    ATTR_CONDITION_CLEAR_NIGHT: ("Clear-Night", "Mostly-Clear-Night"),
    ATTR_CONDITION_CLOUDY: ("Cloudy-Night",),
    ATTR_CONDITION_FOG: ("Haze-Fog-Dust-Smoke-Night",),
    ATTR_CONDITION_HAIL: ("Med-Heavy-Rain-Night",),
    ATTR_CONDITION_LIGHTNING: ("Thunderstorms-Night",),
    ATTR_CONDITION_LIGHTNING_RAINY: ("Thunderstorms-Night",),
    ATTR_CONDITION_PARTLYCLOUDY: ("Partly-Cloudy-Night", "Mostly-Cloudy-Night"),
    ATTR_CONDITION_POURING: ("Med-Heavy-Rain-Night",),
    ATTR_CONDITION_RAINY: ("Light-Rain-Night",),
    ATTR_CONDITION_SNOWY: (
        "Light-Snow-Night",
        "Med-Heavy-Snow-Night",
        "Snow-And-Wind-Night",
    ),
    ATTR_CONDITION_SNOWY_RAINY: ("Rain-And-Snow-Mix-Night",),
    ATTR_CONDITION_SUNNY: ("Clear-Night", "Mostly-Clear-Night"),
    ATTR_CONDITION_WINDY: ("Mostly-Cloudy-Night",),
    ATTR_CONDITION_WINDY_VARIANT: ("Mostly-Cloudy-Night",),
}

# All known file names. A name consists of a number, the weather, the time of day,
# the temperature level and the place, for example 12_Sunny_Day_Cold_MushroomHouse.
SCENES: Final = (
    "01_Sunny_Day_Default_UrbanCityPark",
    "02_Sunny_Day_Default_MushroomHouse",
    "03_Sunny_Day_Default_LakeBeach",
    "04_Sunny_Day_Default_Hillside",
    "05_Sunny_Day_Default_Creek",
    "06_Sunny_Day_Default_WalkableUrbanStreet",
    "07_Sunny_Day_Default_WalkableUrbanStreet",
    "08_Sunny_Day_Default_MushroomHouse",
    "09_Sunny_Day_Default_LakeBeach",
    "10_Sunny_Day_Cold_UrbanCityPark",
    "11_Sunny_Day_Cold_SculptureGarden",
    "12_Sunny_Day_Cold_MushroomHouse",
    "13_Sunny_Day_Cold_StreetSideCafe-Generic",
    "15_Sunny_Day_Freezing_UrbanCityPark",
    "16_Sunny_Day_Freezing_UrbanCityPark",
    "17_Sunny_Day_Freezing_TrainStation",
    "20_Sunny_Day_Extreme_InsideFroggysHome",
    "21_Clear_Night_Default_TrainStation",
    "22_Clear_Night_Default_Hillside",
    "23_Clear_Night_Default_Hillside",
    "24_Clear_Night_Default_MushroomHouse",
    "25_Clear_Night_Default_UrbanCityPark",
    "26_Clear_Night_Cold_Hillside",
    "27_Clear_Night_Cold_MushroomHouse",
    "28_Clear_Night_Freezing_MushroomHouse",
    "29_Clear_Night_Freezing_MushroomHouse",
    "31_Clear_Night_Extreme_InsideFroggysHome",
    "32_Mostly-Sunny_Day_Default_LakeBeach",
    "33_Mostly-Sunny_Day_Default_Hillside",
    "34_Mostly-Sunny_Day_Default_Creek",
    "35_Mostly-Sunny_Day_Default_MushroomHouse",
    "36_Mostly-Sunny_Day_Default_SculptureGarden",
    "37_Mostly-Sunny_Day_Cold_UrbanCityPark",
    "38_Mostly-Sunny_Day_Cold_StreetSideCafe-Generic",
    "40_Mostly-Sunny_Day_Freezing_Hillside",
    "41_Mostly-Sunny_Day_Freezing_LakeBeach",
    "44_Mostly-Sunny_Day_Extreme_InsideFroggysHome",
    "45_Mostly-Clear_Night_Default_Hillside",
    "46_Mostly-Clear_Night_Default_MushroomHouse",
    "47_Mostly-Clear_Night_Default_Hillside",
    "48_Mostly-Clear_Night_Cold_MushroomHouse",
    "49_Mostly-Clear_Night_Cold_Hillside",
    "50_Mostly-Clear_Night_Freezing_Hillside",
    "51_Mostly-Clear_Night_Freezing_MushroomHouse",
    "54_Mostly-Clear_Night_Extreme_InsideFroggysHome",
    "55_Partly-Cloudy-Day_Default_UrbanCityPark",
    "56_Partly-Cloudy_Day_Default_Hillside",
    "57_Partly-Cloudy_Day_Default_SculptureGarden",
    "58_Partly-Cloudy_Day_Default_LakeBeach",
    "59_Partly-Cloudy_Day_Default_UrbanCityPark",
    "60_Partly-Cloudy_Day_Default_WalkableUrbanStreet",
    "61_Partly-Cloudy_Day_Default_WalkableUrbanStreet",
    "62_Partly-Cloudy_Day_Default_TrainStation",
    "63_Partly-Cloudy_Day_Default_MushroomHouse",
    "64_Partly-Cloudy_Day_Cold_Creek",
    "65_Partly-Cloudy_Day_Cold_Hillside",
    "66_Partly-Cloudy_Day_Cold_UrbanCityPark",
    "67_Partly-Cloudy_Day_Cold_StreetSideCafe-Generic",
    "69_Partly-Cloudy_Day_Freezing_UrbanCityPark",
    "70_Partly-Cloudy_Day_Freezing_Creek",
    "71_Partly-Cloudy_Day_Freezing_StreetSideCafe-Generic",
    "74_Partly-Cloudy_Day_Extreme_InsideFroggysHome",
    "75_Partly-Cloudy_Night_Default_Hillside",
    "76_Partly-Cloudy_Night_Default_MushroomHouse",
    "77_Partly-Cloudy_Night_Default_StreetsideCafe-Generic",
    "79_Partly-Cloudy_Night_Default_Hillside",
    "80_Partly-Cloudy_Night_Default_TrainStation",
    "81_Partly-Cloudy_Night_Cold_Hillside",
    "82_Partly-Cloudy_Night_Freezing_MushroomHouse",
    "84_Partly-Cloudy_Night_Extreme_InsideFroggysHome",
    "85_Mostly-Cloudy_Day_Default_SculptureGarden",
    "86_Mostly-Cloudy_Day_Default_StreetSideCafe-Generic",
    "88_Mostly-Cloudy_Day_Default_Creek",
    "89_Mostly-Cloudy_Day_Default_UrbanCityPark",
    "90_Mostly-Cloudy_Day_Default_MushroomHouse",
    "91_Mostly-Cloudy_Day_Default_UrbanCityPark",
    "92_Mostly-Cloudy_Day_Default_LakeBeach",
    "93_Mostly-Cloudy_Day_Cold_StreetSideCafe-Generic",
    "95_Mostly-Cloudy_Day_Cold_Hillside",
    "96_Mostly-Cloudy_Day_Freezing_StreetSideCafe-Generic",
    "98_Mostly-Cloudy_Day_Freezing_Creek",
    "101_Mostly-Cloudy_Day_Extreme_InsideFroggysHome",
    "102_Mostly-Cloudy_Night_Default_TrainStation",
    "103_Mostly-Cloudy_Night_Default_StreetsideCafe-Generic",
    "105_Mostly-Cloudy_Night_Default_Hillside",
    "106_Mostly-Cloudy_Night_Default_MushroomHouse",
    "107_Mostly-Cloudy_Night_Cold_TrainStation",
    "108_Mostly-Cloudy_Night_Cold_Hillside",
    "109_Mostly-Cloudy_Night_Freezing_UrbanCityPark",
    "110_Mostly-Cloudy_Night_Freezing_MushroomHouse",
    "112_Mostly-Cloudy_Night_Extreme_InsideFroggysHome",
    "113_Cloudy_Day_Default_Hillside",
    "114_Cloudy_Day_Default_SculptureGarden",
    "115_Cloudy_Day_Default_LakeBeach",
    "116_Cloudy_Day_Cold_Hillside",
    "117_Cloudy_Day_Cold_SculptureGarden",
    "118_Cloudy_Day_Cold_StreetSideCafe-Generic",
    "120_Cloudy_Day_Freezing_Hillside",
    "122_Cloudy_Day_Extreme_InsideFroggysHome",
    "123_Windy-Breezy_Day_Default_LakeBeach",
    "124_Windy-Breezy_Day_Default_Creek",
    "125_Windy-Breezy_Day_Default_UrbanCityPark",
    "126_Windy-Breezy_Day_Cold_WalkableUrbanStreet",
    "127_Windy-Breezy_Day_Cold_WalkableUrbanStreet",
    "128_Windy-Breezy_Day_Cold_Creek",
    "129_Windy-Breezy_Day_Cold_SculptureGarden",
    "130_Windy-Breezy_Day_Freezing_MushroomHouse",
    "133_Windy-Breezy_Day_Extreme_InsideFroggysHome",
    "134_Light-Rain_Day_Default_UrbanCityPark",
    "135_Light-Rain_Day_Default_TrainStation",
    "136_Light-Rain_Day_Default_StreetSideCafe-Generic",
    "138_Light-Rain_Day_Default_SculptureGarden",
    "139_Light-Rain_Day_Cold_SculptureGarden",
    "140_Light-Rain_Day_Cold_MushroomHouse",
    "141_Light-Rain_Day_Cold_UrbanCityPark",
    "142_Light-Rain_Day_Extreme_InsideFroggysHome",
    "144_Light-Rain_Night_Default_TrainStation",
    "145_Light-Rain_Night_Default_WalkableUrbanStreet",
    "146_Light-Rain_Night_Default_WalkableUrbanStreet",
    "147_Light-Rain_Night_Default_Hillside",
    "148_Light-Rain_Night_Cold_MushroomHouse",
    "149_Light-Rain_Night_Cold_StreetsideCafe-Generic",
    "151_Light-Rain_Night_Cold_MushroomHouse",
    "152_Light-Rain_Night_Extreme_InsideFroggysHome",
    "153_Med-Heavy-Rain_Day_Default_TrainStation",
    "154_Med-Heavy-Rain_Day_Default_TrainStation",
    "155_Med-Heavy-Rain_Day_Default_Hillside",
    "156_Med_Heavy_Rain_Day_Default_MushroomHouse",
    "157_Med-Heavy-Rain_Day_Cold_Creek",
    "158_Med-Heavy-Rain_Day_Cold_UrbanCityPark",
    "159_Med-Heavy-Rain_Day_Cold_WalkableUrbanStreet",
    "160_Med-Heavy-Rain_Day_Cold_WalkableUrbanStreet",
    "161_Med-Heavy-Rain_Day_Extreme_InsideFroggysHome",
    "162_Med-Heavy-Rain_Night_Default_MushroomHouse",
    "163_Med-Heavy-Rain_Night_Default_TrainStation",
    "164_Med-Heavy-Rain_Night_Default_StreetsideCafe-Generic",
    "166_Med-Heavy-Rain_Night_Default_StreetsideCafe-Generic",
    "168_Med-Heavy-Rain_Night_Cold_MushroomHouse",
    "169_Med-Heavy-Rain_Night_Cold_MushroomHouse",
    "170_Med-Heavy-Rain_Night_Cold_StreetsideCafe-Generic",
    "172_Med-Heavy-Rain_Night_Extreme_InsideFroggysHome",
    "173_Thunderstorms_Day_Default_MushroomHouse",
    "174_Thunderstorms_Day_Default_StreetSideCafe-Generic",
    "176_Thunderstorms_Day_Default_WalkableUrbanStreet",
    "177_Thunderstorms_Day_Default_WalkableUrbanStreet",
    "178_Thunderstorms_Day_Default_MushroomHouse",
    "179_Thunderstorms_Day_Cold_MushroomHouse",
    "180_Thunderstorms_Day_Cold_WalkableUrbanStreet",
    "181_Thunderstorms_Day_Cold_WalkableUrbanStreet",
    "184_Thunderstorms_Day_Extreme_InsideFroggysHome",
    "185_Thunderstorms_Night_Default_MushroomHouse",
    "186_Thunderstorms_Night_Default_MushroomHouse",
    "187_Thunderstorms_Night_Default_StreetsideCafe-Generic",
    "189_Thunderstorms_Night_Default_WalkableUrbanStreet",
    "190_Thunderstorms_Night_Default_WalkableUrbanStreet",
    "192_Thunderstorms_Night_Cold_WalkableUrbanStreet",
    "193_Thunderstorms_Night_Cold_StreetsideCafe-Generic",
    "195_Thunderstorms_Night_Cold_MushroomHouse",
    "196_Thunderstorms_Night_Extreme_InsideFroggysHome",
    "200_Rain-Hail-Sleet_Day_Freezing_WalkableUrbanStreet",
    "221_Light-Snow_Day_Default_StreetSideCafe-Generic",
    "223_Light-Snow_Day_Default_MushroomHouse",
    "224_Light-Snow_Day_Default_MushroomHouse",
    "225_Light-Snow_Day_Default_Hillside",
    "226_Light-Snow_Day_Extreme_InsideFroggysHome",
    "227_Light-Snow_Night_Default_MushroomHouse",
    "228_Light-Snow_Night_Default_Hillside",
    "229_Light-Snow_Night_Default_StreetsideCafe-Generic",
    "231_Light-Snow_Night_Extreme_InsideFroggysHome",
    "232_Med-Heavy-Snow_Day_Default_StreetSideCafe-Generic",
    "234_Med-Heavy-Snow_Day_Default_Creek",
    "235_Med-Heavy-Snow_Day_Default_MushroomHouse",
    "236_Med-Heavy-Snow_Day_Default_UrbanCityPark",
    "237_Med-Heavy-Snow_Day_Extreme_InsideFroggysHome",
    "238_Med-Heavy-Snow_Night_Default_MushroomHouse",
    "239_Med-Heavy-Snow_Night_Default_StreetsideCafe-Generic",
    "241_Med-Heavy-Snow_Night_Default_TrainStation",
    "242_Med-Heavy-Snow_Night_Extreme_InsideFroggysHome",
    "243_Snow_And_Wind_Day_Default_StreetSideCafe-Generic",
    "245_Snow-And-Wind_Day_Default_UrbanCityPark",
    "246_Snow-And-Wind_Day_Default_Hillside",
    "247_Snow-And-Wind_Day_Default_TrainStation",
    "248_Snow-And-Wind_Day_Extreme_InsideFroggysHome",
    "249_Snow_And_Wind_Night_Default_MushroomHouse",
    "250_Snow_And_Wind_Night_Default_StreetsideCafe-Generic",
    "252_Snow_And_Wind_Night_Default_TrainStation",
    "253_Snow-And-Wind_Night_Extreme_InsideFroggysHome",
    "254_Rain-And-Snow-Mix_Day_Cold_UrbanCityPark",
    "255_Rain_And_Snow-Mix_Day_Freezing_MushroomHouse",
    "256_Rain_And_Snow-Mix_Day_Freezing_MushroomHouse",
    "257_Rain-And-Snow-Mix_Day_Extreme_InsideFroggysHome",
    "258_Rain_And_Snow-Mix_Night_Night_Cold_StreetsideCafe-Generic",
    "260_Rain_And_Snow-Mix_Night_Freezing_MushroomHouse",
    "263_Haze-Fog-Dust-Smoke_Day_Default_MushroomHouse",
    "264_Haze-Fog-Dust-Smoke_Day_Default_StreetSideCafe-Generic",
    "266_Haze-Fog-Dust-Smoke_Day_Default_UrbanCityPark",
    "267_Haze-Fog-Dust-Smoke_Day_Default_SculptureGarden",
    "268_Haze-Fog-Dust-Smoke_Day_Default_TrainStation",
    "269_Haze-Fog-Dust-Smoke_Day_Cold_MushroomHouse",
    "270_Haze-Fog-Dust-Smoke_Day_Freezing_StreetSideCafe-Generic",
    "273_Haze-Fog-Dust-Smoke_Day_Extreme_InsideFroggysHome",
    "274_Haze-Fog-Dust-Smoke_Night_Default_MushroomHouse",
    "275_Haze-Fog-Dust-Smoke_Night_Default_StreetsideCafe-Generic",
    "277_Haze-Fog-Dust-Smoke_Night_Default_Hillside",
    "278_Haze-Fog-Dust-Smoke_Night_Default_Hillside",
    "279_Haze-Fog-Dust-Smoke_Night_Default_TrainStation",
    "280_Haze-Fog-Dust-Smoke_Night_Cold_Hillside",
    "281_Haze-Fog-Dust-Smoke_Night_Freezing_MushroomHouse",
    "283_Haze-Fog-Dust-Smoke_Night_Extreme_InsideFroggysHome",
    "284_Cloudy_Night_Default_TrainStation",
    "285_Cloudy_Night_Default_StreetsideCafe-Generic",
    "287_Cloudy_Night_Default_Hillside",
    "288_Cloudy_Night_Cold_TrainStation",
    "289_Cloudy_Night_Cold_Hillside",
    "290_Cloudy_Night_Freezing_UrbanCityPark",
    "291_Cloudy_Night_Freezing_MushroomHouse",
    "293_Cloudy_Night_Extreme_InsideFroggysHome",
)


def _group(scenes: Iterable[str]) -> dict[tuple[str, str], list[str]]:
    """Group the scenes by the weather with the time of day, and by the level."""
    groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for scene in scenes:
        # Google separates the words with hyphens and underscores at random.
        words = scene.replace("_", "-").split("-")
        time = words.index("Day" if "Day" in words else "Night")
        level = next(level for level in LEVELS if level in words)
        groups["-".join(words[1 : time + 1]), level].append(scene)
    return dict(groups)


_SCENES_BY_GROUP: Final = _group(SCENES)


def scene_urls(
    condition: str, *, is_day: bool, temperature: float | None
) -> tuple[str, ...]:
    """Return the image URLs of all scenes that fit the weather, at least one."""
    groups = (DAY_GROUPS if is_day else NIGHT_GROUPS).get(condition, ())
    for level in _levels(temperature):
        if scenes := [
            scene
            for group in groups
            for scene in _SCENES_BY_GROUP.get((group, level), ())
        ]:
            return tuple(IMAGE_URL.format(scene=scene) for scene in scenes)
    fallback = DAY_FALLBACK_SCENE if is_day else NIGHT_FALLBACK_SCENE
    return (IMAGE_URL.format(scene=fallback),)


def _levels(temperature: float | None) -> tuple[str, ...]:
    """Return the levels for the temperature, from the best to the last resort."""
    if temperature is None or COLD_MAX < temperature < EXTREME_HEAT_MIN:
        return ("Default", "Cold", "Freezing")
    if temperature >= EXTREME_HEAT_MIN:
        return ("Extreme", "Default", "Cold", "Freezing")
    if temperature > FREEZING_MAX:
        return ("Cold", "Default", "Freezing")
    if temperature > EXTREME_COLD_MAX:
        return ("Freezing", "Cold", "Default")
    return ("Extreme", "Freezing", "Cold", "Default")
