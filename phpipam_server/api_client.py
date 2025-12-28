"""phpIPAM API client."""

from typing import Any, Dict, Optional

import requests

from .config import PhpipamConfig
from .modules import (
    AddressesModule,
    DevicesModule,
    LocationsModule,
    NameserversModule,
    PrefixesModule,
    SectionsModule,
    SubnetsModule,
    ToolsModule,
    VlansModule,
    VrfsModule,
)


class PhpipamAPIError(Exception):
    """phpIPAM API error."""

    pass


class PhpipamClient:
    """Client for phpIPAM API interactions."""

    def __init__(self, config: PhpipamConfig):
        """Initialize phpIPAM client.

        Args:
            config: PhpipamConfig instance with API credentials
        """
        self.config = config
        self.base_url = f"{config.base_url}/api/{config.app_id}"

        # Initialize all API modules
        self.sections = SectionsModule(self)
        self.subnets = SubnetsModule(self)
        self.addresses = AddressesModule(self)
        self.vlans = VlansModule(self)
        self.vrfs = VrfsModule(self)
        self.devices = DevicesModule(self)
        self.tools = ToolsModule(self)
        self.locations = LocationsModule(self)
        self.nameservers = NameserversModule(self)
        self.prefixes = PrefixesModule(self)

    def _make_request(
        self,
        endpoint: str,
        method: str = "GET",
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Make authenticated request to phpIPAM API.

        Args:
            endpoint: API endpoint path
            method: HTTP method (GET, POST, PATCH, DELETE, PUT, OPTIONS)
            data: Request body data
            params: URL query parameters

        Returns:
            API response as dictionary

        Raises:
            PhpipamAPIError: If request fails
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        headers = {"Content-Type": "application/json", "token": self.config.token}

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
                params=params,
                verify=self.config.verify_ssl,
                timeout=self.config.timeout,
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            # Try to extract error message from response
            try:
                error_data = e.response.json()
                error_msg = error_data.get("message", str(e))
            except Exception:
                error_msg = str(e)
            raise PhpipamAPIError(f"API request failed: {error_msg}") from e
        except requests.exceptions.RequestException as e:
            raise PhpipamAPIError(f"API request failed: {e}") from e

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """GET request to phpIPAM API.

        Args:
            endpoint: API endpoint
            params: URL query parameters

        Returns:
            API response
        """
        return self._make_request(endpoint, method="GET", params=params)

    def post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """POST request to phpIPAM API.

        Args:
            endpoint: API endpoint
            data: Request body data

        Returns:
            API response
        """
        return self._make_request(endpoint, method="POST", data=data)

    def patch(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """PATCH request to phpIPAM API.

        Args:
            endpoint: API endpoint
            data: Request body data

        Returns:
            API response
        """
        return self._make_request(endpoint, method="PATCH", data=data)

    def put(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """PUT request to phpIPAM API.

        Args:
            endpoint: API endpoint
            data: Request body data

        Returns:
            API response
        """
        return self._make_request(endpoint, method="PUT", data=data)

    def delete(self, endpoint: str) -> Dict[str, Any]:
        """DELETE request to phpIPAM API.

        Args:
            endpoint: API endpoint

        Returns:
            API response
        """
        return self._make_request(endpoint, method="DELETE")

    def options(self, endpoint: str) -> Dict[str, Any]:
        """OPTIONS request to phpIPAM API.

        Args:
            endpoint: API endpoint

        Returns:
            API response
        """
        return self._make_request(endpoint, method="OPTIONS")
