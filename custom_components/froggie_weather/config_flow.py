"""Config flow for the Froggie Weather integration."""

from typing import Any

import probatio
from homeassistant.components.weather.const import DOMAIN as WEATHER_DOMAIN
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_ENTITY_ID
from homeassistant.helpers.selector import (
    EntitySelector,
    EntitySelectorConfig,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)

from .const import CONF_STYLE, DEFAULT_STYLE, DOMAIN
from .scenes import STYLES

SCHEMA = probatio.Schema(
    {
        probatio.Required(CONF_ENTITY_ID): EntitySelector(
            EntitySelectorConfig(domain=WEATHER_DOMAIN)
        ),
        probatio.Required(CONF_STYLE, default=DEFAULT_STYLE): SelectSelector(
            SelectSelectorConfig(
                options=list(STYLES),
                mode=SelectSelectorMode.LIST,
                translation_key=CONF_STYLE,
            )
        ),
    }
)


class FroggieWeatherConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Froggie Weather."""

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask which weather entity to illustrate, and how."""
        if user_input is not None:
            self._async_abort_entries_match(
                {CONF_ENTITY_ID: user_input[CONF_ENTITY_ID]}
            )
            return self.async_create_entry(
                title=self._source_name(user_input), data=user_input
            )
        return self.async_show_form(step_id="user", data_schema=SCHEMA)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Change the weather entity or the style of an existing entry."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            self._async_abort_entries_match(
                {CONF_ENTITY_ID: user_input[CONF_ENTITY_ID]}
            )
            return self.async_update_reload_and_abort(
                entry, title=self._source_name(user_input), data=user_input
            )
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=self.add_suggested_values_to_schema(SCHEMA, entry.data),
        )

    def _source_name(self, user_input: dict[str, Any]) -> str:
        """Return the name of the chosen weather entity."""
        entity_id: str = user_input[CONF_ENTITY_ID]
        state = self.hass.states.get(entity_id)
        return state.name if state else entity_id
