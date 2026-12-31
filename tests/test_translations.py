"""Tests for the translations of the Froggie Weather integration."""

import json
from pathlib import Path
from typing import Any

import pytest

from custom_components import froggie_weather

TRANSLATIONS = Path(froggie_weather.__file__).parent / "translations"


def _keys(value: Any, path: str = "") -> set[str]:
    """Return the paths of all texts in a translation."""
    if not isinstance(value, dict):
        return {path}
    return {key for name in value for key in _keys(value[name], f"{path}.{name}")}


def _load(file: Path) -> Any:
    return json.loads(file.read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    "file", sorted(TRANSLATIONS.glob("*.json")), ids=lambda f: f.stem
)
def test_translation_has_the_same_texts_as_english(file: Path) -> None:
    """Every language translates exactly the texts that exist in English."""
    assert _keys(_load(file)) == _keys(_load(TRANSLATIONS / "en.json"))
