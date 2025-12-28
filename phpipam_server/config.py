"""Configuration management for phpIPAM MCP Server."""

import os
from dataclasses import dataclass


@dataclass
class PhpipamConfig:
    """phpIPAM API configuration."""

    base_url: str
    app_id: str
    token: str
    verify_ssl: bool = True
    timeout: int = 30


def get_phpipam_config() -> PhpipamConfig:
    """Get phpIPAM configuration from environment variables."""
    base_url = os.getenv("PHPIPAM_URL")
    app_id = os.getenv("PHPIPAM_APP_ID")
    token = os.getenv("PHPIPAM_APP_CODE")

    if not base_url:
        raise ValueError("PHPIPAM_URL environment variable is required")
    if not app_id:
        raise ValueError("PHPIPAM_APP_ID environment variable is required")
    if not token:
        raise ValueError("PHPIPAM_APP_CODE environment variable is required")

    return PhpipamConfig(
        base_url=base_url.rstrip("/"),
        app_id=app_id,
        token=token,
        verify_ssl=os.getenv("PHPIPAM_VERIFY_SSL", "true").lower() != "false",
        timeout=int(os.getenv("PHPIPAM_TIMEOUT", "30")),
    )
