"""VLANs module for phpIPAM API."""

from typing import Any, Dict, List, Optional

from .base import BaseModule


class VlansModule(BaseModule):
    """Module for managing phpIPAM VLANs."""

    def list_all(
        self,
        include_fields: Optional[List[str]] = None,
        show_all_fields: bool = False,
    ) -> Dict[str, Any]:
        """List all VLANs.

        Args:
            include_fields: Specific fields to include
            show_all_fields: Include all fields

        Returns:
            API response with VLANs data
        """
        result = self.client.get("vlan/")

        if not result.get("success"):
            return result

        vlans = result.get("data", [])

        if not show_all_fields:
            default_fields = ["vlanId", "domainId", "name", "number", "description"]
            fields = include_fields or default_fields
            vlans = self._filter_fields(vlans, include=fields)

        result["data"] = vlans
        return result

    def get_by_id(self, vlan_id: str) -> Dict[str, Any]:
        """Get VLAN by ID.

        Args:
            vlan_id: VLAN ID

        Returns:
            API response with VLAN data
        """
        return self.client.get(f"vlan/{vlan_id}/")

    def search(self, search_term: str) -> Dict[str, Any]:
        """Search VLANs by name or number.

        Args:
            search_term: Search term

        Returns:
            API response with search results
        """
        return self.client.get(f"vlan/search/{search_term}/")

    def get_subnets(self, vlan_id: str) -> Dict[str, Any]:
        """Get subnets associated with VLAN.

        Args:
            vlan_id: VLAN ID

        Returns:
            API response with subnets
        """
        return self.client.get(f"vlan/{vlan_id}/subnets/")

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new VLAN.

        Args:
            data: VLAN data (name, number, description, domainId, etc.)

        Returns:
            API response with created VLAN ID
        """
        return self.client.post("vlan/", data)

    def update(self, vlan_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update a VLAN.

        Args:
            vlan_id: VLAN ID
            data: Updated VLAN data

        Returns:
            API response
        """
        data["id"] = vlan_id
        return self.client.patch(f"vlan/{vlan_id}/", data)

    def delete(self, vlan_id: str) -> Dict[str, Any]:
        """Delete a VLAN.

        Args:
            vlan_id: VLAN ID

        Returns:
            API response
        """
        return self.client.delete(f"vlan/{vlan_id}/")

    def get_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for VLANs.

        Returns:
            API response with custom fields
        """
        return self.client.get("vlan/custom_fields/")

    # L2 Domains (VLAN Domains)
    def list_domains(self) -> Dict[str, Any]:
        """List all L2 domains.

        Returns:
            API response with domains
        """
        return self.client.get("l2domains/")

    def get_domain(self, domain_id: str) -> Dict[str, Any]:
        """Get L2 domain by ID.

        Args:
            domain_id: Domain ID

        Returns:
            API response with domain data
        """
        return self.client.get(f"l2domains/{domain_id}/")

    def get_domain_vlans(self, domain_id: str) -> Dict[str, Any]:
        """Get all VLANs in a domain.

        Args:
            domain_id: Domain ID

        Returns:
            API response with VLANs
        """
        return self.client.get(f"l2domains/{domain_id}/vlans/")

    def create_domain(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new L2 domain.

        Args:
            data: Domain data (name, description, etc.)

        Returns:
            API response with created domain ID
        """
        return self.client.post("l2domains/", data)

    def update_domain(self, domain_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an L2 domain.

        Args:
            domain_id: Domain ID
            data: Updated domain data

        Returns:
            API response
        """
        data["id"] = domain_id
        return self.client.patch(f"l2domains/{domain_id}/", data)

    def delete_domain(self, domain_id: str) -> Dict[str, Any]:
        """Delete an L2 domain.

        Args:
            domain_id: Domain ID

        Returns:
            API response
        """
        return self.client.delete(f"l2domains/{domain_id}/")

    def get_domain_custom_fields(self) -> Dict[str, Any]:
        """Get custom fields for L2 domains.

        Returns:
            API response with custom fields
        """
        return self.client.get("l2domains/custom_fields/")
