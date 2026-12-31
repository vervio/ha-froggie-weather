# CONTRIBUTING

## Tests

Tests need Python 3.14:

```bash
python3.14 -m venv .venv
.venv/bin/pip install -r requirements-test.txt
.venv/bin/pytest
```

## Scenes

The scenes for each weather condition are listed in
[`scenes_v1.py`](custom_components/froggie_weather/scenes_v1.py) and
[`scenes_v2.py`](custom_components/froggie_weather/scenes_v2.py). The v2 list comes from
[bignutty/google-weather-icons](https://github.com/bignutty/google-weather-icons) and has gaps in its numbering, because
Google does not publish the full one. To add a scene, put its file name in `SCENES`.

## Marketplace

The repository has the layout that the Home Assistant Marketplace expects.
The Marketplace installs only from public repositories, so it works once this one is public and has a GitHub release.
