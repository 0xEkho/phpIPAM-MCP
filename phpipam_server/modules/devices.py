"""Devices module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class DevicesModule(BaseModule):
    """Module for managing phpIPAM devices."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all devices.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with devices data
        """
        result = self.client.get("devices/")

        if not result.get("success"):
            return result

        devices = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "hostname", "ip_addr", "type", "description", "location"]
            fields = include_fields or default_fields
            devices = self._filter_fields(devices, include=fields)

        result["data"] = devices
        return result

    def get_by_id(self, device_id: str) -> Dict[str, Any]:
        """Get device by ID.

        Args:
            device_id: Device ID

        Returns:
            API response with device data
        """
        return self.client.get(f"devices/{device_id}/")

    def search(self, search_term: str) -> Dict[str, Any]:
        """Search devices by hostname or IP.

        Args:
            search_term: Search term

        Returns:
            API response with search results
        """
        return self.client.get(f"devices/search/{search_term}/")

    def get_subnets(self, device_id: str) -> Dict[str, Any]:
        """Get subnets associated with device.

        Args:
            device_id: Device ID

        Returns:
            API response with subnets
        """
        return self.client.get(f"devices/{device_id}/subnets/")

    def get_addresses(self, device_id: str) -> Dict[str, Any]:
        """Get IP addresses associated with device.

        Args:
            device_id: Device ID

        Returns:
            API response with addresses
        """
        return self.client.get(f"devices/{device_id}/addresses/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new device.

        Args:
            data: Device data (hostname, ip_addr, type, description, location, etc.)

        Returns:
            API response with created device ID
        """
        return self.client.post("devices/", data)

    def update(self, device_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a device.

        Args:
            device_id: Device ID
            data: Updated device data

        Returns:
            API response
        """
        data["id"] = device_id
        return self.client.patch(f"devices/{device_id}/", data)

    def delete(self, device_id: str) -> Dict[str, Any]:
        """Delete a device.

        Args:
            device_id: Device ID

        Returns:
            API response
        """
        return self.client.delete(f"devices/{device_id}/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for devices.

        Returns:
            API response with custom fields
        """
        return self.client.get("devices/custom_fields/")
