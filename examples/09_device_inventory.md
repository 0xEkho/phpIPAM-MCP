# phpipam.devices.list - Device Inventory

## Purpose

Retrieve comprehensive inventory of network devices including hostnames, IP addresses, device types, and locations. Essential for asset management and network documentation.

## When to Use

- Generating device inventory reports
- Auditing network equipment
- Planning hardware refreshes
- Troubleshooting device issues
- Maintaining asset databases

## Use Case

**Scenario**: IT asset management team needs complete inventory of all network devices with types, locations, and IP addresses for annual audit compliance.

**User Prompt**: "List all network devices in phpIPAM with their details"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "asset-mgmt@company.com",
      "correlation_id": "annual-inventory-2024"
    },
    "tool": "phpipam.devices.list",
    "args": {
      "show_all_fields": false
    }
  }' | jq
```

### Arguments

- **show_all_fields** (optional): Include all fields
  - `false` (default): Essential fields (id, hostname, ip_addr, type, description, location)
  - `true`: Complete device data including custom fields

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "Found 45 devices:\n{'id': '1', 'hostname': 'core-sw-01', 'ip_addr': '192.168.1.1', 'type': 'Switch', 'description': 'Core network switch', 'location': 'Datacenter A'}\n{'id': '2', 'hostname': 'dist-sw-02', 'ip_addr': '192.168.1.2', 'type': 'Switch', 'description': 'Distribution switch', 'location': 'Datacenter A'}"
  },
  "meta": {
    "tool": "phpipam.devices.list"
  }
}
```

### Response Fields

- **id**: Device identifier
- **hostname**: Device hostname
- **ip_addr**: Management IP address
- **type**: Device type (Switch, Router, Firewall, etc.)
- **description**: Device description/purpose
- **location**: Physical location

## Device Management Workflow

### Search Specific Device
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.devices.search", "args": {"search_term": "core-sw"}}' | jq
```

### Get Device Details
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.devices.get", "args": {"device_id": "1"}}' | jq
```

### List Device IP Addresses
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.devices.get_addresses", "args": {"device_id": "1"}}' | jq
```

## Tips

- **Maintain accurate inventory** with regular updates
- **Use consistent device types** for reporting
- **Link devices to locations** for asset tracking
- **Document management IPs** for access
- **Associate subnets** for network mapping

## Related Examples

- [02 - Search Addresses](02_search_addresses.md)
- [10 - Location Management](10_location_management.md)
