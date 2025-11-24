import os
import re
import tomllib
from typing import Optional
from .app_config import AppConfig

_config: Optional[AppConfig] = None

ENV_PATTERN = re.compile(r"^\$\{(\w+)\}$")


def _resolve_env_vars(data):
    """
    Recursively replaces ${VAR_NAME} values with environment variables
    in strings inside dicts and lists.
    """
    if isinstance(data, dict):
        return {k: _resolve_env_vars(v) for k, v in data.items()}

    if isinstance(data, list):
        return [_resolve_env_vars(item) for item in data]

    if isinstance(data, str):
        match = ENV_PATTERN.match(data)
        if match:
            env_name = match.group(1)
            env_value = os.getenv(env_name)

            if env_value is None:
                raise RuntimeError(
                    f"Missing environment variable: {env_name}"
                )

            return env_value

    return data



def load_config(path: Optional[str] = None) -> AppConfig:
    global _config

    if _config is not None:
        return _config

    if not os.path.exists(path):
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path, "rb") as f:
        raw_data = tomllib.load(f)

    if "app_config" not in raw_data:
        raise KeyError("Missing [app_config] section in config file")

    section = raw_data["app_config"]

    # Resolve ${ENV_VAR} placeholders
    resolved_section = _resolve_env_vars(section)

    _config = AppConfig(**resolved_section)
    return _config


def get_config() -> AppConfig:
    if _config is None:
        raise RuntimeError("Config not loaded. Call load_config() first.")
    return _config