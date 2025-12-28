"""Locations module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class LocationsModule(BaseModule):
    """Module for managing phpIPAM locations."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all locations.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with locations data
        """
        result = self.client.get("tools/locations/")

        if not result.get("success"):
            return result

        locations = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "name", "description", "address", "lat", "long"]
            fields = include_fields or default_fields
            locations = self._filter_fields(locations, include=fields)

        result["data"] = locations
        return result

    def get_by_id(self, location_id: str) -> Dict[str, Any]:
        """Get location by ID.

        Args:
            location_id: Location ID

        Returns:
            API response with location data
        """
        return self.client.get(f"tools/locations/{location_id}/")

    def get_subnets(self, location_id: str) -> Dict[str, Any]:
        """Get subnets associated with location.

        Args:
            location_id: Location ID

        Returns:
            API response with subnets
        """
        return self.client.get(f"tools/locations/{location_id}/subnets/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new location.

        Args:
            data: Location data (name, description, address, lat, long, etc.)

        Returns:
            API response with created location ID
        """
        return self.client.post("tools/locations/", data)

    def update(self, location_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a location.

        Args:
            location_id: Location ID
            data: Updated location data

        Returns:
            API response
        """
        data["id"] = location_id
        return self.client.patch(f"tools/locations/{location_id}/", data)

    def delete(self, location_id: str) -> Dict[str, Any]:
        """Delete a location.

        Args:
            location_id: Location ID

        Returns:
            API response
        """
        return self.client.delete(f"tools/locations/{location_id}/")
