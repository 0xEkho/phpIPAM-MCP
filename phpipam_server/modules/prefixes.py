"""Prefixes module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class PrefixesModule(BaseModule):
    """Module for managing phpIPAM prefixes."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all prefixes.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with prefixes data
        """
        result = self.client.get("prefix/")

        if not result.get("success"):
            return result

        prefixes = result.get("data", [])

        if not show_all_fields:
            default_fields = ["id", "prefix", "mask", "description", "customer"]
            fields = include_fields or default_fields
            prefixes = self._filter_fields(prefixes, include=fields)

        result["data"] = prefixes
        return result

    def search(self, prefix: str) -> Dict[str, Any]:
        """Search for a specific prefix.

        Args:
            prefix: Prefix to search (e.g., 192.168.0.0/16)

        Returns:
            API response with prefix data
        """
        return self.client.get(f"prefix/{prefix}/")

    def get_address(self, prefix: str, address: str) -> Dict[str, Any]:
        """Get specific address in prefix.

        Args:
            prefix: Prefix (e.g., 192.168.0.0/16)
            address: IP address

        Returns:
            API response with address data
        """
        return self.client.get(f"prefix/{prefix}/{address}/")

    def get_first_free_prefix(self, prefix: str, mask: int) -> Dict[str, Any]:
        """Get first available prefix within a larger prefix.

        Args:
            prefix: Parent prefix
            mask: Mask for requested prefix

        Returns:
            API response with first free prefix
        """
        return self.client.get(f"prefix/{prefix}/first_subnet/{mask}/")
