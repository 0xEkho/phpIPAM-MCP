# phpipam.subnets.create - Subnet Management

## Purpose

Create new subnets within sections with full configuration including CIDR, description, VLAN association, and hierarchical relationships. Essential for network planning and infrastructure expansion.

## When to Use

- Provisioning new network segments
- Expanding existing networks
- Creating isolated test environments
- Implementing network segmentation
- Planning datacenter builds

## Use Case

**Scenario**: Network team needs to create new /24 production subnet 10.100.50.0/24 in datacenter section with VLAN 100 assignment for new application deployment.

**User Prompt**: "Create subnet 10.100.50.0/24 in section 5 with description 'Production App Tier' and assign to VLAN 100"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "network-planning@company.com",
      "correlation_id": "datacenter-expansion-2024"
    },
    "tool": "phpipam.subnets.create",
    "args": {
      "section_id": "5",
      "subnet": "10.100.50.0",
      "mask": "24",
      "description": "Production App Tier - Application Servers",
      "vlan_id": "100"
    }
  }' | jq
```

### Arguments

- **section_id** (required): Target section identifier
- **subnet** (required): Network address (e.g., "10.100.50.0")
- **mask** (required): Subnet mask as integer (e.g., "24" for /24)
- **description** (optional): Subnet purpose/description
- **vlan_id** (optional): Associated VLAN identifier
- **master_subnet_id** (optional): Parent subnet for hierarchical subnets

## Expected Response

### Success
```json
{
  "status": "ok",
  "data": {
    "result": "✅ Subnet created successfully: 10.100.50.0/24 (ID: 125)"
  },
  "meta": {
    "tool": "phpipam.subnets.create"
  }
}
```

### Error - Subnet Overlaps
```json
{
  "status": "error",
  "error": {
    "code": "api_error",
    "message": "Subnet overlaps with existing subnet"
  }
}
```

## Pre-creation Validation

### Check for Overlaps
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.search", "args": {"cidr": "10.100.50.0/24"}}' | jq
```

### Verify Section Exists
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.sections.get", "args": {"section_id": "5"}}' | jq
```

### Check VLAN Validity
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.vlans.get", "args": {"vlan_id": "100"}}' | jq
```

## Hierarchical Subnets

### Create Parent Subnet
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.subnets.create",
    "args": {
      "section_id": "5",
      "subnet": "10.100.0.0",
      "mask": "16",
      "description": "Production Network - Aggregate"
    }
  }' | jq
```

### Create Child Subnet
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.subnets.create",
    "args": {
      "section_id": "5",
      "subnet": "10.100.50.0",
      "mask": "24",
      "description": "Production App Tier",
      "master_subnet_id": "124",
      "vlan_id": "100"
    }
  }' | jq
```

## Post-creation Actions

### Verify Creation
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get", "args": {"subnet_id": "125", "with_usage": true}}' | jq
```

### List in Section
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.sections.get_subnets", "args": {"section_id": "5"}}' | jq
```

## Common Patterns

### Standard Server Subnet
```json
{
  "section_id": "5",
  "subnet": "192.168.10.0",
  "mask": "24",
  "description": "Production Web Servers",
  "vlan_id": "10"
}
```

### Management Network
```json
{
  "section_id": "3",
  "subnet": "10.255.0.0",
  "mask": "16",
  "description": "Out-of-band Management",
  "vlan_id": "1"
}
```

### Point-to-Point Link
```json
{
  "section_id": "2",
  "subnet": "172.16.100.0",
  "mask": "30",
  "description": "Router-to-Router Link"
}
```

## Tips

- **Use hierarchical subnets** for better organization
- **Assign VLANs** during creation
- **Follow naming conventions** in descriptions
- **Check strict mode** in section settings
- **Plan for growth** - don't use entire address space immediately
- **Document thoroughly** in description field

## Related Examples

- [01 - List Sections](01_list_sections.md)
- [03 - Subnet Usage](03_subnet_usage.md)
- [08 - VLAN Audit](08_vlan_audit.md)
