# phpipam.sections.list - List All Sections

## Purpose

Retrieve complete list of IP sections from phpIPAM. Sections are top-level organizational units grouping related subnets. Essential for understanding network structure and organization.

## When to Use

- Getting overview of network organization
- Building automated documentation
- Finding section IDs for other operations
- Auditing section structure and hierarchy
- Preparing IP address space allocation reports

## Use Case

**Scenario**: Network team needs to document all network sections for compliance audit, including section names, descriptions, and strict mode settings.

**User Prompt**: "List all IP sections in phpIPAM with their details"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "network-audit@company.com",
      "correlation_id": "sections-inventory-2024"
    },
    "tool": "phpipam.sections.list",
    "args": {
      "show_all_fields": false
    }
  }' | jq
```

### Arguments

- **show_all_fields** (optional): Include all available fields
  - `false` (default): Essential fields only (id, name, description, masterSection, strictMode)
  - `true`: Complete section data including permissions, ordering, display settings

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "Found 8 sections:\n{'id': '1', 'name': 'Customers', 'description': 'Customer networks', 'masterSection': '0', 'strictMode': '1'}\n{'id': '2', 'name': 'Infrastructure', 'description': 'Internal infrastructure', 'masterSection': '0', 'strictMode': '1'}\n{'id': '3', 'name': 'Management', 'description': 'Management networks', 'masterSection': '0', 'strictMode': '0'}"
  },
  "meta": {
    "tool": "phpipam.sections.list"
  }
}
```

### Response Fields

**Default fields** (`show_all_fields: false`):
- **id**: Section identifier
- **name**: Section display name
- **description**: Section description
- **masterSection**: Parent section ID ('0' = top-level)
- **strictMode**: Strict subnet checking ('1' = enabled, '0' = disabled)

**Additional fields** (`show_all_fields: true`):
- **permissions**: User/group permissions (JSON)
- **subnetOrdering**: Subnet sort order
- **order**: Display order in phpIPAM
- **editDate**: Last modification timestamp
- **showVLAN**, **showVRF**: Column display flags
- **DNS**: Associated DNS resolver

## Follow-up Actions

### View Subnets in Section
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.sections.get_subnets", "args": {"section_id": "1"}}' | jq
```

### Get Section Details
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.sections.get", "args": {"section_id": "1"}}' | jq
```

## Tips

- Start with `show_all_fields: false` to reduce response size
- Note section IDs for subsequent operations
- strictMode='1' prevents overlapping subnets
- masterSection='0' indicates top-level sections
- Use descriptive names for better organization

## Related Examples

- [07 - Subnet Management](07_subnet_management.md)
- [02 - Search Addresses](02_search_addresses.md)
