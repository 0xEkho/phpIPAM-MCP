"""MCP tools for phpIPAM operations - Comprehensive API coverage."""

from typing import Any, Dict, Optional

from .api_client import PhpipamClient


def format_list_response(result: Dict[str, Any], item_name: str = "items") -> str:
    """Format list API response into readable string."""
    if not result.get("success"):
        return f"Error: {result.get('message', 'Unknown error')}"

    data = result.get("data", [])
    if not data:
        return f"No {item_name} found"

    if isinstance(data, list):
        count = len(data)
        items_str = "\n".join([str(item) for item in data[:10]])
        if count > 10:
            items_str += f"\n... and {count - 10} more"
        return f"Found {count} {item_name}:\n{items_str}"

    return str(data)


def format_single_response(result: Dict[str, Any], item_name: str = "item") -> str:
    """Format single item API response into readable string."""
    if not result.get("success"):
        return f"Error: {result.get('message', 'Not found')}"

    data = result.get("data")
    if not data:
        return f"{item_name.capitalize()} not found"

    return str(data)


def format_operation_response(result: Dict[str, Any], operation: str = "Operation") -> str:
    """Format operation response (create/update/delete)."""
    if result.get("success"):
        message = result.get("message", f"{operation} completed")
        item_id = result.get("id", result.get("data", {}).get("id", ""))
        if item_id:
            return f"✅ {message} (ID: {item_id})"
        return f"✅ {message}"
    return f"❌ {operation} failed: {result.get('message', 'Unknown error')}"


class PhpipamTools:
    """MCP tools for phpIPAM - Complete API coverage."""

    def __init__(self, client: PhpipamClient):
        """Initialize tools with phpIPAM client."""
        self.client = client

    # =========================================================================
    # SECTIONS
    # =========================================================================

    def sections_list(self, show_all_fields: bool = False) -> str:
        """List all sections."""
        result = self.client.sections.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "sections")

    def sections_get(self, section_id: str) -> str:
        """Get section by ID."""
        result = self.client.sections.get_by_id(section_id)
        return format_single_response(result, "section")

    def sections_get_subnets(self, section_id: str, show_all_fields: bool = False) -> str:
        """Get subnets in a section."""
        result = self.client.sections.get_subnets(section_id, show_all_fields=show_all_fields)
        return format_list_response(result, "subnets")

    def sections_create(
        self,
        name: str,
        description: str = "",
        master_section: Optional[str] = None,
        strict_mode: bool = False,
    ) -> str:
        """Create a new section."""
        data = {
            "name": name,
            "description": description,
            "strictMode": "1" if strict_mode else "0",
        }
        if master_section:
            data["masterSection"] = master_section

        result = self.client.sections.create(data)
        return format_operation_response(result, "Section creation")

    def sections_update(
        self, section_id: str, name: Optional[str] = None, description: Optional[str] = None
    ) -> str:
        """Update a section."""
        data = {}
        if name:
            data["name"] = name
        if description:
            data["description"] = description

        if not data:
            return "No fields to update"

        result = self.client.sections.update(section_id, data)
        return format_operation_response(result, "Section update")

    def sections_delete(self, section_id: str) -> str:
        """Delete a section."""
        result = self.client.sections.delete(section_id)
        return format_operation_response(result, "Section deletion")

    # =========================================================================
    # SUBNETS
    # =========================================================================

    def subnets_list(self, show_all_fields: bool = False) -> str:
        """List all subnets."""
        result = self.client.subnets.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "subnets")

    def subnets_get(self, subnet_id: str, with_usage: bool = False) -> str:
        """Get subnet by ID."""
        result = self.client.subnets.get_by_id(subnet_id, with_usage=with_usage)
        return format_single_response(result, "subnet")

    def subnets_search(self, cidr: str) -> str:
        """Search subnet by CIDR."""
        result = self.client.subnets.search(cidr)
        return format_single_response(result, "subnet")

    def subnets_get_usage(self, subnet_id: str) -> str:
        """Get subnet usage statistics."""
        result = self.client.subnets.get_usage(subnet_id)
        return format_single_response(result, "usage")

    def subnets_get_addresses(self, subnet_id: str, show_all_fields: bool = False) -> str:
        """Get all addresses in subnet."""
        result = self.client.subnets.get_addresses(subnet_id, show_all_fields=show_all_fields)
        return format_list_response(result, "addresses")

    def subnets_get_first_free(self, subnet_id: str) -> str:
        """Get first available IP in subnet."""
        result = self.client.subnets.get_first_free_address(subnet_id)
        return format_single_response(result, "first free IP")

    def subnets_get_slaves(self, subnet_id: str, recursive: bool = False) -> str:
        """Get child subnets."""
        if recursive:
            result = self.client.subnets.get_slaves_recursive(subnet_id)
        else:
            result = self.client.subnets.get_slaves(subnet_id)
        return format_list_response(result, "child subnets")

    def subnets_create(
        self,
        section_id: str,
        subnet: str,
        mask: str,
        description: str = "",
        vlan_id: Optional[str] = None,
        master_subnet_id: Optional[str] = None,
    ) -> str:
        """Create a new subnet."""
        data = {
            "sectionId": section_id,
            "subnet": subnet,
            "mask": mask,
            "description": description,
        }
        if vlan_id:
            data["vlanId"] = vlan_id
        if master_subnet_id:
            data["masterSubnetId"] = master_subnet_id

        result = self.client.subnets.create(data)
        return format_operation_response(result, "Subnet creation")

    def subnets_update(
        self,
        subnet_id: str,
        description: Optional[str] = None,
        vlan_id: Optional[str] = None,
    ) -> str:
        """Update a subnet."""
        data = {}
        if description:
            data["description"] = description
        if vlan_id:
            data["vlanId"] = vlan_id

        if not data:
            return "No fields to update"

        result = self.client.subnets.update(subnet_id, data)
        return format_operation_response(result, "Subnet update")

    def subnets_delete(self, subnet_id: str) -> str:
        """Delete a subnet."""
        result = self.client.subnets.delete(subnet_id)
        return format_operation_response(result, "Subnet deletion")

    def subnets_truncate(self, subnet_id: str) -> str:
        """Delete all addresses in subnet."""
        result = self.client.subnets.truncate(subnet_id)
        return format_operation_response(result, "Subnet truncation")

    # =========================================================================
    # ADDRESSES
    # =========================================================================

    def addresses_list(self, show_all_fields: bool = False) -> str:
        """List all IP addresses."""
        result = self.client.addresses.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "addresses")

    def addresses_get(self, address_id: str) -> str:
        """Get address by ID."""
        result = self.client.addresses.get_by_id(address_id)
        return format_single_response(result, "address")

    def addresses_search(self, search_term: str) -> str:
        """Search addresses by IP or hostname."""
        result = self.client.addresses.search(search_term)
        return format_list_response(result, "addresses")

    def addresses_search_mac(self, mac_address: str) -> str:
        """Search addresses by MAC address."""
        result = self.client.addresses.search_mac(mac_address)
        return format_list_response(result, "addresses")

    def addresses_get_first_free(self, subnet_id: str) -> str:
        """Get first free IP in subnet."""
        result = self.client.addresses.get_first_free(subnet_id)
        return format_single_response(result, "first free IP")

    def addresses_create(
        self,
        subnet_id: str,
        ip: Optional[str] = None,
        hostname: str = "",
        description: str = "",
        mac: str = "",
        owner: str = "",
    ) -> str:
        """Create/reserve an IP address."""
        data = {
            "subnetId": subnet_id,
            "hostname": hostname,
            "description": description,
        }
        if ip:
            data["ip"] = ip
        if mac:
            data["mac"] = mac
        if owner:
            data["owner"] = owner

        if ip:
            result = self.client.addresses.create(data)
        else:
            result = self.client.addresses.create_first_free(subnet_id, data)

        return format_operation_response(result, "Address creation")

    def addresses_update(
        self,
        address_id: str,
        hostname: Optional[str] = None,
        description: Optional[str] = None,
        mac: Optional[str] = None,
        owner: Optional[str] = None,
    ) -> str:
        """Update an IP address."""
        data = {}
        if hostname:
            data["hostname"] = hostname
        if description:
            data["description"] = description
        if mac:
            data["mac"] = mac
        if owner:
            data["owner"] = owner

        if not data:
            return "No fields to update"

        result = self.client.addresses.update(address_id, data)
        return format_operation_response(result, "Address update")

    def addresses_delete(self, address_id: str, remove_dns: bool = False) -> str:
        """Delete an IP address."""
        result = self.client.addresses.delete(address_id, remove_dns=remove_dns)
        return format_operation_response(result, "Address deletion")

    def addresses_ping(self, address_id: str) -> str:
        """Ping an IP address."""
        result = self.client.addresses.ping(address_id)
        return format_single_response(result, "ping result")

    def addresses_tags_list(self) -> str:
        """List all address tags."""
        result = self.client.addresses.get_tags()
        return format_list_response(result, "tags")

    def addresses_tags_get_addresses(self, tag_id: str) -> str:
        """Get addresses with specific tag."""
        result = self.client.addresses.get_tag_addresses(tag_id)
        return format_list_response(result, "addresses")

    # =========================================================================
    # VLANS
    # =========================================================================

    def vlans_list(self, show_all_fields: bool = False) -> str:
        """List all VLANs."""
        result = self.client.vlans.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "VLANs")

    def vlans_get(self, vlan_id: str) -> str:
        """Get VLAN by ID."""
        result = self.client.vlans.get_by_id(vlan_id)
        return format_single_response(result, "VLAN")

    def vlans_search(self, search_term: str) -> str:
        """Search VLANs."""
        result = self.client.vlans.search(search_term)
        return format_list_response(result, "VLANs")

    def vlans_get_subnets(self, vlan_id: str) -> str:
        """Get subnets in VLAN."""
        result = self.client.vlans.get_subnets(vlan_id)
        return format_list_response(result, "subnets")

    def vlans_create(
        self,
        name: str,
        number: int,
        description: str = "",
        domain_id: Optional[str] = None,
    ) -> str:
        """Create a new VLAN."""
        data = {
            "name": name,
            "number": number,
            "description": description,
        }
        if domain_id:
            data["domainId"] = domain_id

        result = self.client.vlans.create(data)
        return format_operation_response(result, "VLAN creation")

    def vlans_update(
        self,
        vlan_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
    ) -> str:
        """Update a VLAN."""
        data = {}
        if name:
            data["name"] = name
        if description:
            data["description"] = description

        if not data:
            return "No fields to update"

        result = self.client.vlans.update(vlan_id, data)
        return format_operation_response(result, "VLAN update")

    def vlans_delete(self, vlan_id: str) -> str:
        """Delete a VLAN."""
        result = self.client.vlans.delete(vlan_id)
        return format_operation_response(result, "VLAN deletion")

    # L2 Domains
    def vlans_domains_list(self) -> str:
        """List all L2 domains."""
        result = self.client.vlans.list_domains()
        return format_list_response(result, "L2 domains")

    def vlans_domains_get(self, domain_id: str) -> str:
        """Get L2 domain by ID."""
        result = self.client.vlans.get_domain(domain_id)
        return format_single_response(result, "L2 domain")

    def vlans_domains_get_vlans(self, domain_id: str) -> str:
        """Get VLANs in domain."""
        result = self.client.vlans.get_domain_vlans(domain_id)
        return format_list_response(result, "VLANs")

    # =========================================================================
    # VRFS
    # =========================================================================

    def vrfs_list(self, show_all_fields: bool = False) -> str:
        """List all VRFs."""
        result = self.client.vrfs.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "VRFs")

    def vrfs_get(self, vrf_id: str) -> str:
        """Get VRF by ID."""
        result = self.client.vrfs.get_by_id(vrf_id)
        return format_single_response(result, "VRF")

    def vrfs_search(self, search_term: str) -> str:
        """Search VRFs."""
        result = self.client.vrfs.search(search_term)
        return format_list_response(result, "VRFs")

    def vrfs_get_subnets(self, vrf_id: str) -> str:
        """Get subnets in VRF."""
        result = self.client.vrfs.get_subnets(vrf_id)
        return format_list_response(result, "subnets")

    def vrfs_create(
        self,
        name: str,
        rd: str,
        description: str = "",
    ) -> str:
        """Create a new VRF."""
        data = {
            "name": name,
            "rd": rd,
            "description": description,
        }

        result = self.client.vrfs.create(data)
        return format_operation_response(result, "VRF creation")

    def vrfs_update(
        self,
        vrf_id: str,
        name: Optional[str] = None,
        rd: Optional[str] = None,
        description: Optional[str] = None,
    ) -> str:
        """Update a VRF."""
        data = {}
        if name:
            data["name"] = name
        if rd:
            data["rd"] = rd
        if description:
            data["description"] = description

        if not data:
            return "No fields to update"

        result = self.client.vrfs.update(vrf_id, data)
        return format_operation_response(result, "VRF update")

    def vrfs_delete(self, vrf_id: str) -> str:
        """Delete a VRF."""
        result = self.client.vrfs.delete(vrf_id)
        return format_operation_response(result, "VRF deletion")

    # =========================================================================
    # DEVICES
    # =========================================================================

    def devices_list(self, show_all_fields: bool = False) -> str:
        """List all devices."""
        result = self.client.devices.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "devices")

    def devices_get(self, device_id: str) -> str:
        """Get device by ID."""
        result = self.client.devices.get_by_id(device_id)
        return format_single_response(result, "device")

    def devices_search(self, search_term: str) -> str:
        """Search devices."""
        result = self.client.devices.search(search_term)
        return format_list_response(result, "devices")

    def devices_get_subnets(self, device_id: str) -> str:
        """Get subnets for device."""
        result = self.client.devices.get_subnets(device_id)
        return format_list_response(result, "subnets")

    def devices_get_addresses(self, device_id: str) -> str:
        """Get addresses for device."""
        result = self.client.devices.get_addresses(device_id)
        return format_list_response(result, "addresses")

    def devices_create(
        self,
        hostname: str,
        ip_addr: str = "",
        device_type: str = "",
        description: str = "",
        location_id: Optional[str] = None,
    ) -> str:
        """Create a new device."""
        data = {
            "hostname": hostname,
            "ip_addr": ip_addr,
            "type": device_type,
            "description": description,
        }
        if location_id:
            data["location"] = location_id

        result = self.client.devices.create(data)
        return format_operation_response(result, "Device creation")

    def devices_update(
        self,
        device_id: str,
        hostname: Optional[str] = None,
        ip_addr: Optional[str] = None,
        description: Optional[str] = None,
    ) -> str:
        """Update a device."""
        data = {}
        if hostname:
            data["hostname"] = hostname
        if ip_addr:
            data["ip_addr"] = ip_addr
        if description:
            data["description"] = description

        if not data:
            return "No fields to update"

        result = self.client.devices.update(device_id, data)
        return format_operation_response(result, "Device update")

    def devices_delete(self, device_id: str) -> str:
        """Delete a device."""
        result = self.client.devices.delete(device_id)
        return format_operation_response(result, "Device deletion")

    # =========================================================================
    # LOCATIONS
    # =========================================================================

    def locations_list(self, show_all_fields: bool = False) -> str:
        """List all locations."""
        result = self.client.locations.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "locations")

    def locations_get(self, location_id: str) -> str:
        """Get location by ID."""
        result = self.client.locations.get_by_id(location_id)
        return format_single_response(result, "location")

    def locations_get_subnets(self, location_id: str) -> str:
        """Get subnets at location."""
        result = self.client.locations.get_subnets(location_id)
        return format_list_response(result, "subnets")

    def locations_create(
        self,
        name: str,
        address: str = "",
        description: str = "",
        lat: Optional[float] = None,
        long: Optional[float] = None,
    ) -> str:
        """Create a new location."""
        data = {
            "name": name,
            "address": address,
            "description": description,
        }
        if lat is not None:
            data["lat"] = str(lat)
        if long is not None:
            data["long"] = str(long)

        result = self.client.locations.create(data)
        return format_operation_response(result, "Location creation")

    def locations_update(
        self,
        location_id: str,
        name: Optional[str] = None,
        address: Optional[str] = None,
        description: Optional[str] = None,
    ) -> str:
        """Update a location."""
        data = {}
        if name:
            data["name"] = name
        if address:
            data["address"] = address
        if description:
            data["description"] = description

        if not data:
            return "No fields to update"

        result = self.client.locations.update(location_id, data)
        return format_operation_response(result, "Location update")

    def locations_delete(self, location_id: str) -> str:
        """Delete a location."""
        result = self.client.locations.delete(location_id)
        return format_operation_response(result, "Location deletion")

    # =========================================================================
    # NAMESERVERS
    # =========================================================================

    def nameservers_list(self, show_all_fields: bool = False) -> str:
        """List all nameservers."""
        result = self.client.nameservers.list_all(show_all_fields=show_all_fields)
        return format_list_response(result, "nameservers")

    def nameservers_get(self, nameserver_id: str) -> str:
        """Get nameserver by ID."""
        result = self.client.nameservers.get_by_id(nameserver_id)
        return format_single_response(result, "nameserver")

    # =========================================================================
    # TOOLS & UTILITIES
    # =========================================================================

    def tools_search(self, search_term: str) -> str:
        """Global search across phpIPAM."""
        result = self.client.tools.search(search_term)
        return format_list_response(result, "results")

    def tools_ping(self, address: str) -> str:
        """Ping an IP address."""
        result = self.client.tools.ping(address)
        return format_single_response(result, "ping result")
