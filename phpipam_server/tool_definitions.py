"""Tool definitions for phpIPAM MCP Server."""

from typing import Any, Dict, List

# Tool definitions: (name, description, parameters)
TOOL_DEFINITIONS: List[tuple[str, str, Dict[str, Any]]] = [
    # SECTIONS
    (
        "phpipam.sections.list",
        "List all sections from phpIPAM",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields in response",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.sections.get",
        "Get section by ID",
        {
            "type": "object",
            "properties": {"section_id": {"type": "string", "description": "Section ID"}},
            "required": ["section_id"],
        },
    ),
    (
        "phpipam.sections.get_subnets",
        "Get subnets in a section",
        {
            "type": "object",
            "properties": {
                "section_id": {"type": "string", "description": "Section ID"},
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                },
            },
            "required": ["section_id"],
        },
    ),
    (
        "phpipam.sections.create",
        "Create a new section",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Section name"},
                "description": {
                    "type": "string",
                    "description": "Section description",
                    "default": "",
                },
                "master_section": {"type": "string", "description": "Master section ID (optional)"},
                "strict_mode": {
                    "type": "boolean",
                    "description": "Enable strict mode",
                    "default": False,
                },
            },
            "required": ["name"],
        },
    ),
    (
        "phpipam.sections.update",
        "Update a section",
        {
            "type": "object",
            "properties": {
                "section_id": {"type": "string", "description": "Section ID"},
                "name": {"type": "string", "description": "New section name"},
                "description": {"type": "string", "description": "New description"},
            },
            "required": ["section_id"],
        },
    ),
    (
        "phpipam.sections.delete",
        "Delete a section",
        {
            "type": "object",
            "properties": {"section_id": {"type": "string", "description": "Section ID"}},
            "required": ["section_id"],
        },
    ),
    # SUBNETS
    (
        "phpipam.subnets.list",
        "List all subnets",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.subnets.get",
        "Get subnet by ID",
        {
            "type": "object",
            "properties": {
                "subnet_id": {"type": "string", "description": "Subnet ID"},
                "with_usage": {
                    "type": "boolean",
                    "description": "Include usage statistics",
                    "default": False,
                },
            },
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.search",
        "Search subnet by CIDR",
        {
            "type": "object",
            "properties": {
                "cidr": {"type": "string", "description": "CIDR notation (e.g., 192.168.1.0/24)"}
            },
            "required": ["cidr"],
        },
    ),
    (
        "phpipam.subnets.get_usage",
        "Get subnet usage statistics",
        {
            "type": "object",
            "properties": {"subnet_id": {"type": "string", "description": "Subnet ID"}},
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.get_addresses",
        "Get all addresses in subnet",
        {
            "type": "object",
            "properties": {
                "subnet_id": {"type": "string", "description": "Subnet ID"},
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                },
            },
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.get_first_free",
        "Get first available IP in subnet",
        {
            "type": "object",
            "properties": {"subnet_id": {"type": "string", "description": "Subnet ID"}},
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.get_slaves",
        "Get child subnets",
        {
            "type": "object",
            "properties": {
                "subnet_id": {"type": "string", "description": "Parent subnet ID"},
                "recursive": {
                    "type": "boolean",
                    "description": "Include all descendants",
                    "default": False,
                },
            },
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.create",
        "Create a new subnet",
        {
            "type": "object",
            "properties": {
                "section_id": {"type": "string", "description": "Section ID"},
                "subnet": {"type": "string", "description": "Network address (e.g., 192.168.1.0)"},
                "mask": {"type": "string", "description": "Subnet mask (e.g., 24)"},
                "description": {
                    "type": "string",
                    "description": "Subnet description",
                    "default": "",
                },
                "vlan_id": {"type": "string", "description": "VLAN ID (optional)"},
                "master_subnet_id": {
                    "type": "string",
                    "description": "Parent subnet ID (optional)",
                },
            },
            "required": ["section_id", "subnet", "mask"],
        },
    ),
    (
        "phpipam.subnets.update",
        "Update a subnet",
        {
            "type": "object",
            "properties": {
                "subnet_id": {"type": "string", "description": "Subnet ID"},
                "description": {"type": "string", "description": "New description"},
                "vlan_id": {"type": "string", "description": "New VLAN ID"},
            },
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.delete",
        "Delete a subnet",
        {
            "type": "object",
            "properties": {"subnet_id": {"type": "string", "description": "Subnet ID"}},
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.subnets.truncate",
        "Delete all IP addresses in subnet",
        {
            "type": "object",
            "properties": {"subnet_id": {"type": "string", "description": "Subnet ID"}},
            "required": ["subnet_id"],
        },
    ),
    # ADDRESSES
    (
        "phpipam.addresses.list",
        "List all IP addresses",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.addresses.get",
        "Get IP address by ID",
        {
            "type": "object",
            "properties": {"address_id": {"type": "string", "description": "Address ID"}},
            "required": ["address_id"],
        },
    ),
    (
        "phpipam.addresses.search",
        "Search by IP or hostname",
        {
            "type": "object",
            "properties": {
                "search_term": {"type": "string", "description": "IP address or hostname to search"}
            },
            "required": ["search_term"],
        },
    ),
    (
        "phpipam.addresses.search_mac",
        "Search by MAC address",
        {
            "type": "object",
            "properties": {
                "mac_address": {"type": "string", "description": "MAC address to search"}
            },
            "required": ["mac_address"],
        },
    ),
    (
        "phpipam.addresses.get_first_free",
        "Get first available IP in subnet",
        {
            "type": "object",
            "properties": {"subnet_id": {"type": "string", "description": "Subnet ID"}},
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.addresses.create",
        "Create/reserve an IP address",
        {
            "type": "object",
            "properties": {
                "subnet_id": {"type": "string", "description": "Subnet ID"},
                "ip": {
                    "type": "string",
                    "description": "Specific IP (optional - auto-assigned if omitted)",
                },
                "hostname": {"type": "string", "description": "Hostname", "default": ""},
                "description": {"type": "string", "description": "Description", "default": ""},
                "mac": {"type": "string", "description": "MAC address", "default": ""},
                "owner": {"type": "string", "description": "Owner", "default": ""},
            },
            "required": ["subnet_id"],
        },
    ),
    (
        "phpipam.addresses.update",
        "Update an IP address",
        {
            "type": "object",
            "properties": {
                "address_id": {"type": "string", "description": "Address ID"},
                "hostname": {"type": "string", "description": "New hostname"},
                "description": {"type": "string", "description": "New description"},
                "mac": {"type": "string", "description": "New MAC address"},
                "owner": {"type": "string", "description": "New owner"},
            },
            "required": ["address_id"],
        },
    ),
    (
        "phpipam.addresses.delete",
        "Delete an IP address",
        {
            "type": "object",
            "properties": {
                "address_id": {"type": "string", "description": "Address ID"},
                "remove_dns": {
                    "type": "boolean",
                    "description": "Also remove DNS records",
                    "default": False,
                },
            },
            "required": ["address_id"],
        },
    ),
    (
        "phpipam.addresses.ping",
        "Ping an IP address",
        {
            "type": "object",
            "properties": {"address_id": {"type": "string", "description": "Address ID"}},
            "required": ["address_id"],
        },
    ),
    (
        "phpipam.addresses.tags.list",
        "List all address tags",
        {"type": "object", "properties": {}, "required": []},
    ),
    (
        "phpipam.addresses.tags.get_addresses",
        "Get addresses with specific tag",
        {
            "type": "object",
            "properties": {"tag_id": {"type": "string", "description": "Tag ID"}},
            "required": ["tag_id"],
        },
    ),
    # VLANS
    (
        "phpipam.vlans.list",
        "List all VLANs",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.vlans.get",
        "Get VLAN by ID",
        {
            "type": "object",
            "properties": {"vlan_id": {"type": "string", "description": "VLAN ID"}},
            "required": ["vlan_id"],
        },
    ),
    (
        "phpipam.vlans.search",
        "Search VLANs by name or number",
        {
            "type": "object",
            "properties": {"search_term": {"type": "string", "description": "Search term"}},
            "required": ["search_term"],
        },
    ),
    (
        "phpipam.vlans.get_subnets",
        "Get subnets in a VLAN",
        {
            "type": "object",
            "properties": {"vlan_id": {"type": "string", "description": "VLAN ID"}},
            "required": ["vlan_id"],
        },
    ),
    (
        "phpipam.vlans.create",
        "Create a new VLAN",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "VLAN name"},
                "number": {"type": "integer", "description": "VLAN number (1-4094)"},
                "description": {"type": "string", "description": "Description", "default": ""},
                "domain_id": {"type": "string", "description": "L2 domain ID (optional)"},
            },
            "required": ["name", "number"],
        },
    ),
    (
        "phpipam.vlans.update",
        "Update a VLAN",
        {
            "type": "object",
            "properties": {
                "vlan_id": {"type": "string", "description": "VLAN ID"},
                "name": {"type": "string", "description": "New name"},
                "description": {"type": "string", "description": "New description"},
            },
            "required": ["vlan_id"],
        },
    ),
    (
        "phpipam.vlans.delete",
        "Delete a VLAN",
        {
            "type": "object",
            "properties": {"vlan_id": {"type": "string", "description": "VLAN ID"}},
            "required": ["vlan_id"],
        },
    ),
    (
        "phpipam.vlans.domains.list",
        "List all L2 domains",
        {"type": "object", "properties": {}, "required": []},
    ),
    (
        "phpipam.vlans.domains.get",
        "Get L2 domain by ID",
        {
            "type": "object",
            "properties": {"domain_id": {"type": "string", "description": "Domain ID"}},
            "required": ["domain_id"],
        },
    ),
    (
        "phpipam.vlans.domains.get_vlans",
        "Get VLANs in a domain",
        {
            "type": "object",
            "properties": {"domain_id": {"type": "string", "description": "Domain ID"}},
            "required": ["domain_id"],
        },
    ),
    # VRFS
    (
        "phpipam.vrfs.list",
        "List all VRFs",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.vrfs.get",
        "Get VRF by ID",
        {
            "type": "object",
            "properties": {"vrf_id": {"type": "string", "description": "VRF ID"}},
            "required": ["vrf_id"],
        },
    ),
    (
        "phpipam.vrfs.search",
        "Search VRFs by name or RD",
        {
            "type": "object",
            "properties": {"search_term": {"type": "string", "description": "Search term"}},
            "required": ["search_term"],
        },
    ),
    (
        "phpipam.vrfs.get_subnets",
        "Get subnets in a VRF",
        {
            "type": "object",
            "properties": {"vrf_id": {"type": "string", "description": "VRF ID"}},
            "required": ["vrf_id"],
        },
    ),
    (
        "phpipam.vrfs.create",
        "Create a new VRF",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "VRF name"},
                "rd": {"type": "string", "description": "Route distinguisher"},
                "description": {"type": "string", "description": "Description", "default": ""},
            },
            "required": ["name", "rd"],
        },
    ),
    (
        "phpipam.vrfs.update",
        "Update a VRF",
        {
            "type": "object",
            "properties": {
                "vrf_id": {"type": "string", "description": "VRF ID"},
                "name": {"type": "string", "description": "New name"},
                "rd": {"type": "string", "description": "New route distinguisher"},
                "description": {"type": "string", "description": "New description"},
            },
            "required": ["vrf_id"],
        },
    ),
    (
        "phpipam.vrfs.delete",
        "Delete a VRF",
        {
            "type": "object",
            "properties": {"vrf_id": {"type": "string", "description": "VRF ID"}},
            "required": ["vrf_id"],
        },
    ),
    # DEVICES
    (
        "phpipam.devices.list",
        "List all devices",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.devices.get",
        "Get device by ID",
        {
            "type": "object",
            "properties": {"device_id": {"type": "string", "description": "Device ID"}},
            "required": ["device_id"],
        },
    ),
    (
        "phpipam.devices.search",
        "Search devices by hostname or IP",
        {
            "type": "object",
            "properties": {"search_term": {"type": "string", "description": "Search term"}},
            "required": ["search_term"],
        },
    ),
    (
        "phpipam.devices.get_subnets",
        "Get subnets associated with device",
        {
            "type": "object",
            "properties": {"device_id": {"type": "string", "description": "Device ID"}},
            "required": ["device_id"],
        },
    ),
    (
        "phpipam.devices.get_addresses",
        "Get IP addresses for device",
        {
            "type": "object",
            "properties": {"device_id": {"type": "string", "description": "Device ID"}},
            "required": ["device_id"],
        },
    ),
    (
        "phpipam.devices.create",
        "Create a new device",
        {
            "type": "object",
            "properties": {
                "hostname": {"type": "string", "description": "Device hostname"},
                "ip_addr": {"type": "string", "description": "IP address", "default": ""},
                "device_type": {"type": "string", "description": "Device type", "default": ""},
                "description": {"type": "string", "description": "Description", "default": ""},
                "location_id": {"type": "string", "description": "Location ID (optional)"},
            },
            "required": ["hostname"],
        },
    ),
    (
        "phpipam.devices.update",
        "Update a device",
        {
            "type": "object",
            "properties": {
                "device_id": {"type": "string", "description": "Device ID"},
                "hostname": {"type": "string", "description": "New hostname"},
                "ip_addr": {"type": "string", "description": "New IP address"},
                "description": {"type": "string", "description": "New description"},
            },
            "required": ["device_id"],
        },
    ),
    (
        "phpipam.devices.delete",
        "Delete a device",
        {
            "type": "object",
            "properties": {"device_id": {"type": "string", "description": "Device ID"}},
            "required": ["device_id"],
        },
    ),
    # LOCATIONS
    (
        "phpipam.locations.list",
        "List all locations",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.locations.get",
        "Get location by ID",
        {
            "type": "object",
            "properties": {"location_id": {"type": "string", "description": "Location ID"}},
            "required": ["location_id"],
        },
    ),
    (
        "phpipam.locations.get_subnets",
        "Get subnets at location",
        {
            "type": "object",
            "properties": {"location_id": {"type": "string", "description": "Location ID"}},
            "required": ["location_id"],
        },
    ),
    (
        "phpipam.locations.create",
        "Create a new location",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Location name"},
                "address": {"type": "string", "description": "Physical address", "default": ""},
                "description": {"type": "string", "description": "Description", "default": ""},
                "lat": {"type": "number", "description": "Latitude"},
                "long": {"type": "number", "description": "Longitude"},
            },
            "required": ["name"],
        },
    ),
    (
        "phpipam.locations.update",
        "Update a location",
        {
            "type": "object",
            "properties": {
                "location_id": {"type": "string", "description": "Location ID"},
                "name": {"type": "string", "description": "New name"},
                "address": {"type": "string", "description": "New address"},
                "description": {"type": "string", "description": "New description"},
            },
            "required": ["location_id"],
        },
    ),
    (
        "phpipam.locations.delete",
        "Delete a location",
        {
            "type": "object",
            "properties": {"location_id": {"type": "string", "description": "Location ID"}},
            "required": ["location_id"],
        },
    ),
    # NAMESERVERS
    (
        "phpipam.nameservers.list",
        "List all nameservers",
        {
            "type": "object",
            "properties": {
                "show_all_fields": {
                    "type": "boolean",
                    "description": "Include all fields",
                    "default": False,
                }
            },
            "required": [],
        },
    ),
    (
        "phpipam.nameservers.get",
        "Get nameserver by ID",
        {
            "type": "object",
            "properties": {"nameserver_id": {"type": "string", "description": "Nameserver ID"}},
            "required": ["nameserver_id"],
        },
    ),
    # TOOLS
    (
        "phpipam.tools.search",
        "Global search across phpIPAM",
        {
            "type": "object",
            "properties": {"search_term": {"type": "string", "description": "Search term"}},
            "required": ["search_term"],
        },
    ),
    (
        "phpipam.tools.ping",
        "Ping an IP address",
        {
            "type": "object",
            "properties": {"address": {"type": "string", "description": "IP address to ping"}},
            "required": ["address"],
        },
    ),
]
