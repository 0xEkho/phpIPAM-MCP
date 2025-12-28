"""Nameservers module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class NameserversModule(BaseModule):
    """Module for managing phpIPAM nameservers."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all nameservers.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with nameservers data
        """
        result = self.client.get("tools/nameservers/")

        if not result.get("success"):
            return result

        nameservers = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "name", "namesrv1", "description"]
            fields = include_fields or default_fields
            nameservers = self._filter_fields(nameservers, include=fields)

        result["data"] = nameservers
        return result

    def get_by_id(self, nameserver_id: str) -> Dict[str, Any]:
        """Get nameserver by ID.

        Args:
            nameserver_id: Nameserver ID

        Returns:
            API response with nameserver data
        """
        return self.client.get(f"tools/nameservers/{nameserver_id}/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new nameserver.

        Args:
            data: Nameserver data (name, namesrv1, description, etc.)

        Returns:
            API response with created nameserver ID
        """
        return self.client.post("tools/nameservers/", data)

    def update(self, nameserver_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a nameserver.

        Args:
            nameserver_id: Nameserver ID
            data: Updated nameserver data

        Returns:
            API response
        """
        data["id"] = nameserver_id
        return self.client.patch(f"tools/nameservers/{nameserver_id}/", data)

    def delete(self, nameserver_id: str) -> Dict[str, Any]:
        """Delete a nameserver.

        Args:
            nameserver_id: Nameserver ID

        Returns:
            API response
        """
        return self.client.delete(f"tools/nameservers/{nameserver_id}/")
