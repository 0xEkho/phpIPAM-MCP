"""Tools module for phpIPAM API."""

from typing import Any, Dict, Optional

from .base import BaseModule


class ToolsModule(BaseModule):
    """Module for phpIPAM tools and utilities."""

    def search(self, search_term: str) -> Dict[str, Any]:
        """Global search across all phpIPAM objects.

        Args:
            search_term: Term to search for

        Returns:
            API response with search results
        """
        return self.client.get(f"tools/search/{search_term}/")

    def ping(self, address: str) -> Dict[str, Any]:
        """Ping an IP address.

        Args:
            address: IP address to ping

        Returns:
            API response with ping result
        """
        return self.client.post("tools/ping/", {"address": address})

    def scan_subnet(self, subnet_id: str) -> Dict[str, Any]:
        """Scan a subnet for active hosts.

        Args:
            subnet_id: Subnet ID to scan

        Returns:
            API response with scan results
        """
        return self.client.post(f"tools/scan/{subnet_id}/", {})

    def telnet(self, host: str, port: int = 23) -> Dict[str, Any]:
        """Test telnet connectivity.

        Args:
            host: Hostname or IP
            port: Port number (default: 23)

        Returns:
            API response with telnet result
        """
        return self.client.post("tools/telnet/", {"host": host, "port": port})

    def get_prefix_from_ip(self, ip: str) -> Dict[str, Any]:
        """Get subnet prefix from IP address.

        Args:
            ip: IP address

        Returns:
            API response with prefix information
        """
        return self.client.get(f"tools/prefix/{ip}/")

    def get_prefix_overlaps(
        self, subnet: str, mask: int, section_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Check for overlapping subnets.

        Args:
            subnet: Network address
            mask: Subnet mask
            section_id: Optional section ID to limit search

        Returns:
            API response with overlapping subnets
        """
        data = {"subnet": subnet, "mask": mask}
        if section_id:
            data["sectionId"] = section_id
        return self.client.post("tools/overlaps/", data)

    def get_firewall_zone_mapping(self, subnet: str, mask: int) -> Dict[str, Any]:
        """Get firewall zone mapping for subnet.

        Args:
            subnet: Network address
            mask: Subnet mask

        Returns:
            API response with zone mapping
        """
        return self.client.post("tools/firewall_zone/", {"subnet": subnet, "mask": mask})
