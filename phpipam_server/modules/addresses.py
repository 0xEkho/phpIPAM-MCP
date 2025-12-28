"""Addresses module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class AddressesModule(BaseModule):
    """Module for managing phpIPAM IP addresses."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all addresses.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with addresses data
        """
        result = self.client.get("addresses/")

        if not result.get("success"):
            return result

        addresses = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "subnetId", "ip", "hostname", "description", "mac"]
            fields = include_fields or default_fields
            addresses = self._filter_fields(addresses, include=fields)

        result["data"] = addresses
        return result

    def get_by_id(self, address_id: str) -> Dict[str, Any]:
        """Get address by ID.

        Args:
            address_id: Address ID

        Returns:
            API response with address data
        """
        return self.client.get(f"addresses/{address_id}/")

    def search(self, search_term: str) -> Dict[str, Any]:
        """Search for addresses by IP or hostname.

        Args:
            search_term: IP address or hostname to search

        Returns:
            API response with search results
        """
        return self.client.get(f"addresses/search/{search_term}/")

    def search_mac(self, mac_address: str) -> Dict[str, Any]:
        """Search for addresses by MAC address.

        Args:
            mac_address: MAC address to search

        Returns:
            API response with matching addresses
        """
        return self.client.get(f"addresses/search_mac/{mac_address}/")

    def get_first_free(self, subnet_id: str) -> Dict[str, Any]:
        """Get first available IP in subnet.

        Args:
            subnet_id: Subnet ID

        Returns:
            API response with first free IP
        """
        return self.client.get(f"addresses/first_free/{subnet_id}/")

    def get_tags(self) -> Dict[str, Any]:
        """Get all address tags.

        Returns:
            API response with tags
        """
        return self.client.get("addresses/tags/")

    def get_tag(self, tag_id: str) -> Dict[str, Any]:
        """Get specific address tag.

        Args:
            tag_id: Tag ID

        Returns:
            API response with tag data
        """
        return self.client.get(f"addresses/tags/{tag_id}/")

    def get_tag_addresses(self, tag_id: str) -> Dict[str, Any]:
        """Get all addresses with specific tag.

        Args:
            tag_id: Tag ID

        Returns:
            API response with addresses
        """
        return self.client.get(f"addresses/tags/{tag_id}/addresses/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new IP address.

        Args:
            data: Address data (subnetId, ip, hostname, description, mac, owner, etc.)

        Returns:
            API response with created address ID
        """
        return self.client.post("addresses/", data)

    def create_first_free(
        self, subnet_id: str, data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Create address with first available IP in subnet.

        Args:
            subnet_id: Subnet ID
            data: Additional address data (hostname, description, etc.)

        Returns:
            API response with created address
        """
        payload = data or {}
        payload["subnetId"] = subnet_id
        return self.client.post(f"addresses/first_free/{subnet_id}/", payload)

    def update(self, address_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an IP address.

        Args:
            address_id: Address ID
            data: Updated address data

        Returns:
            API response
        """
        data["id"] = address_id
        return self.client.patch(f"addresses/{address_id}/", data)

    def delete(self, address_id: str, remove_dns: bool = False) -> Dict[str, Any]:
        """Delete an IP address.

        Args:
            address_id: Address ID
            remove_dns: Also remove DNS records

        Returns:
            API response
        """
        if remove_dns:
            return self.client.delete(f"addresses/{address_id}/?remove_dns=1")
        return self.client.delete(f"addresses/{address_id}/")

    def ping(self, address_id: str) -> Dict[str, Any]:
        """Ping an IP address.

        Args:
            address_id: Address ID

        Returns:
            API response with ping result
        """
        return self.client.get(f"addresses/{address_id}/ping/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for addresses.

        Returns:
            API response with custom fields
        """
        return self.client.get("addresses/custom_fields/")
