"""VRFs module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class VrfsModule(BaseModule):
    """Module for managing phpIPAM VRFs (Virtual Routing and Forwarding)."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all VRFs.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with VRFs data
        """
        result = self.client.get("vrf/")

        if not result.get("success"):
            return result

        vrfs = result.get("data", [])

        if not show_all_fields:
            default_fields = ["vrfId", "name", "rd", "description"]
            fields = include_fields or default_fields
            vrfs = self._filter_fields(vrfs, include=fields)

        result["data"] = vrfs
        return result

    def get_by_id(self, vrf_id: str) -> Dict[str, Any]:
        """Get VRF by ID.

        Args:
            vrf_id: VRF ID

        Returns:
            API response with VRF data
        """
        return self.client.get(f"vrf/{vrf_id}/")

    def search(self, search_term: str) -> Dict[str, Any]:
        """Search VRFs by name or route distinguisher.

        Args:
            search_term: Search term

        Returns:
            API response with search results
        """
        return self.client.get(f"vrf/search/{search_term}/")

    def get_subnets(self, vrf_id: str) -> Dict[str, Any]:
        """Get subnets in a VRF.

        Args:
            vrf_id: VRF ID

        Returns:
            API response with subnets
        """
        return self.client.get(f"vrf/{vrf_id}/subnets/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new VRF.

        Args:
            data: VRF data (name, rd, description, etc.)

        Returns:
            API response with created VRF ID
        """
        return self.client.post("vrf/", data)

    def update(self, vrf_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a VRF.

        Args:
            vrf_id: VRF ID
            data: Updated VRF data

        Returns:
            API response
        """
        data["id"] = vrf_id
        return self.client.patch(f"vrf/{vrf_id}/", data)

    def delete(self, vrf_id: str) -> Dict[str, Any]:
        """Delete a VRF.

        Args:
            vrf_id: VRF ID

        Returns:
            API response
        """
        return self.client.delete(f"vrf/{vrf_id}/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for VRFs.

        Returns:
            API response with custom fields
        """
        return self.client.get("vrf/custom_fields/")
