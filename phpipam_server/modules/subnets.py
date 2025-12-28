"""Subnets module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class SubnetsModule(BaseModule):
    """Module for managing phpIPAM subnets."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all subnets.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with subnets data
        """
        result = self.client.get("subnets/")

        if not result.get("success"):
            return result

        subnets = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "subnet", "mask", "description", "sectionId"]
            fields = include_fields or default_fields
            subnets = self._filter_fields(subnets, include=fields)

        result["data"] = subnets
        return result

    def get_by_id(self, subnet_id: str, with_usage: bool = False) -> Dict[str, Any]:
        """Get subnet by ID.

        Args:
            subnet_id: Subnet ID
            with_usage: Include usage statistics

        Returns:
            API response with subnet data
        """
        if with_usage:
            return self.client.get(f"subnets/{subnet_id}/usage/")
        return self.client.get(f"subnets/{subnet_id}/")

    def search(self, cidr: str) -> Dict[str, Any]:
        """Search for subnet by CIDR.

        Args:
            cidr: CIDR notation (e.g., 192.168.1.0/24)

        Returns:
            API response with search results
        """
        return self.client.get(f"subnets/cidr/{cidr}/")

    def get_usage(self, subnet_id: str) -> Dict[str, Any]:
        """Get subnet usage statistics.

        Args:
            subnet_id: Subnet ID

        Returns:
            API response with usage data
        """
        return self.client.get(f"subnets/{subnet_id}/usage/")

    def get_addresses(
        self,
        subnet_id: str,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """Get all addresses in a subnet.

        Args:
            subnet_id: Subnet ID
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with addresses data
        """
        result = self.client.get(f"subnets/{subnet_id}/addresses/")

        if not result.get("success"):
            return result

        addresses = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "ip", "hostname", "description", "mac", "owner"]
            fields = include_fields or default_fields
            addresses = self._filter_fields(addresses, include=fields)

        result["data"] = addresses
        return result

    def get_first_free_address(self, subnet_id: str) -> Dict[str, Any]:
        """Get first available IP address in subnet.

        Args:
            subnet_id: Subnet ID

        Returns:
            API response with first free IP
        """
        return self.client.get(f"subnets/{subnet_id}/first_free/")

    def get_slaves(self, subnet_id: str) -> Dict[str, Any]:
        """Get slave subnets (child subnets).

        Args:
            subnet_id: Parent subnet ID

        Returns:
            API response with slave subnets
        """
        return self.client.get(f"subnets/{subnet_id}/slaves/")

    def get_slaves_recursive(self, subnet_id: str) -> Dict[str, Any]:
        """Get slave subnets recursively.

        Args:
            subnet_id: Parent subnet ID

        Returns:
            API response with all descendant subnets
        """
        return self.client.get(f"subnets/{subnet_id}/slaves_recursive/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new subnet.

        Args:
            data: Subnet data (subnet, mask, sectionId, description, vlanId, etc.)

        Returns:
            API response with created subnet ID
        """
        return self.client.post("subnets/", data)

    def create_first_free(
        self, subnet_id: str, mask: int, data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Create first available subnet within a parent subnet.

        Args:
            subnet_id: Parent subnet ID
            mask: Subnet mask for new subnet
            data: Additional subnet data

        Returns:
            API response with created subnet
        """
        payload = data or {}
        payload["mask"] = mask
        return self.client.post(f"subnets/{subnet_id}/first_subnet/{mask}/", payload)

    def update(self, subnet_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a subnet.

        Args:
            subnet_id: Subnet ID
            data: Updated subnet data

        Returns:
            API response
        """
        data["id"] = subnet_id
        return self.client.patch(f"subnets/{subnet_id}/", data)

    def delete(self, subnet_id: str) -> Dict[str, Any]:
        """Delete a subnet.

        Args:
            subnet_id: Subnet ID

        Returns:
            API response
        """
        return self.client.delete(f"subnets/{subnet_id}/")

    def truncate(self, subnet_id: str) -> Dict[str, Any]:
        """Delete all addresses in a subnet.

        Args:
            subnet_id: Subnet ID

        Returns:
            API response
        """
        return self.client.delete(f"subnets/{subnet_id}/truncate/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for subnets.

        Returns:
            API response with custom fields
        """
        return self.client.get("subnets/custom_fields/")
