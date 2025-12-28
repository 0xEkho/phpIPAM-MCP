# phpipam.locations.list - Location Management

## Purpose

Manage physical locations where network infrastructure is deployed, including addresses, GPS coordinates, and facility details. Critical for multi-site deployments and disaster recovery planning.

## When to Use

- Documenting datacenter locations
- Managing branch office networks
- Planning disaster recovery sites
- Generating network topology maps
- Tracking equipment physical locations

## Use Case

**Scenario**: Network operations team needs to document all datacenter and branch locations with addresses and coordinates for emergency response procedures and capacity planning.

**User Prompt**: "List all network locations with their addresses and coordinates"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "network-ops@company.com",
      "correlation_id": "location-audit-2024"
    },
    "tool": "phpipam.locations.list",
    "args": {
      "show_all_fields": false
    }
  }' | jq
```

### Arguments

- **show_all_fields** (optional): Include all available fields
  - `false` (default): Essential fields (id, name, description, address, lat, long)
  - `true`: Complete location data including custom fields

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "Found 8 locations:\n{'id': '1', 'name': 'Paris Datacenter', 'description': 'Primary datacenter', 'address': '123 Rue de Paris, 75001 Paris, France', 'lat': '48.8566', 'long': '2.3522'}\n{'id': '2', 'name': 'London Office', 'description': 'UK headquarters', 'address': '456 Oxford St, London, UK', 'lat': '51.5074', 'long': '-0.1278'}"
  },
  "meta": {
    "tool": "phpipam.locations.list"
  }
}
```

### Response Fields

- **id**: Location identifier
- **name**: Location name
- **description**: Location purpose/details
- **address**: Physical address
- **lat**: Latitude (decimal degrees)
- **long**: Longitude (decimal degrees)

## Location Workflows

### Get Location Details
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.locations.get", "args": {"location_id": "1"}}' | jq
```

### List Subnets at Location
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.locations.get_subnets", "args": {"location_id": "1"}}' | jq
```

## Tips

- **Include GPS coordinates** for mapping applications
- **Use consistent naming** conventions
- **Document contact information** in descriptions
- **Link subnets to locations** for topology
- **Maintain accurate addresses** for emergencies

## Related Examples

- [09 - Device Inventory](09_device_inventory.md)
- [07 - Subnet Management](07_subnet_management.md)
