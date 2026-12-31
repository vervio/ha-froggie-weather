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

## Releases

The Marketplace installs the latest GitHub release. To publish a version:

1. Set `version` in [`manifest.json`](custom_components/froggie_weather/manifest.json) and describe the changes in
   [`CHANGELOG.md`](CHANGELOG.md).
2. Create a GitHub release with that version, preceded by `v`, as the tag and the title, for example `v1.0.0`.

The Marketplace works only with public repositories.
