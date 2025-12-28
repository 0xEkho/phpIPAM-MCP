"""Tests for phpIPAM MCP Server."""

import pytest
from phpipam_mcp_server import __version__


def test_version():
    """Test version is defined."""
    assert __version__ == "0.1.0"


def test_imports():
    """Test basic imports."""
    from phpipam_mcp_server.config import PhpipamConfig, get_phpipam_config
    from phpipam_mcp_server.api_client import PhpipamClient, PhpipamAPIError
    from phpipam_mcp_server.tools import PhpipamTools
    from phpipam_mcp_server.server import create_app

    assert PhpipamConfig is not None
    assert PhpipamClient is not None
    assert PhpipamAPIError is not None
    assert PhpipamTools is not None
    assert create_app is not None
