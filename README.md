# Froggie Weather

A Home Assistant integration that shows the Google weather frog for the weather at your place. Point it at a
weather entity such as `weather.home` and it creates:

- `sensor.froggie_weather`: the URL of the current picture, for templates, automations and Node-RED;
- `image.froggie_weather`: the same picture as an image entity, for dashboards.

The frog comes in two styles, which you choose in the settings:

- **New (v2)**: the frog that Google Search shows on phones now, 1944 × 320 px. It has more scenes for the night and for
  the cold.
- **Classic (v1)**: the previous frog, 2880 × 476 px.

## Installation

Requires Home Assistant 2026.11 or newer.

### From the Marketplace

[![Open this repository in the Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=vervio&repository=ha-froggie-weather&category=integration)

1. Use the button above, or go to **Settings → Marketplace**, choose **Add from link** and enter
   `vervio/ha-froggie-weather`. Home Assistant asks you to connect a GitHub account, if you have not done it yet.
2. Open **Froggie Weather** and select **Install**.

The Marketplace also tells you about new versions.

### By hand

1. Copy `custom_components/froggie_weather` to `/config/custom_components/` on your Home Assistant.
2. Restart Home Assistant.

### Setup

Go to **Settings → Devices & services → Add integration**, pick **Froggie Weather** and choose a weather entity and a
style.

To change the weather entity or the style later, use **Reconfigure** in the menu of the integration entry.

## Dashboard

```yaml
type: picture-entity
entity: image.froggie_weather
show_name: false
show_state: false
```

The image can also be the background of a view, and it changes together with the weather. Edit the view in YAML:

```yaml
background:
  image: media-source://image/image.froggie_weather
  size: contain
  alignment: bottom left
  repeat: no-repeat
```

## How the scene is picked

- **Weather and time of day.** Each condition has its own scenes. The night lasts from sunset to sunrise and has
  separate scenes: in the new style for every condition, in the classic one for sunny, partly cloudy, cloudy, rainy
  and foggy weather.
- **Temperature.** Up to 10 °C the frog wears warm clothes, and up to 0 °C even warmer ones. The new frog also stays at
  home in extreme weather, at -15 °C and below or 35 °C and above. When Google has no scenes for the temperature, the
  closest ones are used. The classic frog has warm clothes only in some sunny and partly cloudy daytime scenes.
- **Date.** When several scenes fit, one is drawn for the day. It stays the same across updates and restarts, and the
  next day brings a new draw.
- **Fallback.** A condition without a scene, such as `exceptional`, shows a neutral picture of the frog at home.

Both entities are unavailable while the weather entity is.

## License and artwork

The code is available under the [MIT License](LICENSE). The license does not cover the pictures.

The frog and its scenes belong to Google. This repository contains only links to the pictures on Google's servers. The
links are not an official API, so Google can change or remove them at any time. This project is not affiliated with
Google.
