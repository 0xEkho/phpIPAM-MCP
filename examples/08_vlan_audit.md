# phpipam.vlans.list - VLAN Audit

## Purpose

Retrieve comprehensive list of configured VLANs including VLAN IDs, names, descriptions, and L2 domain assignments. Critical for network documentation and VLAN management audits.

## When to Use

- Auditing VLAN configurations
- Generating network documentation
- Identifying unused VLANs
- Planning VLAN assignments
- Troubleshooting VLAN issues

## Use Case

**Scenario**: Network team performs quarterly audit to document all VLANs, verify naming conventions, and identify any orphaned or undocumented VLANs.

**User Prompt**: "List all VLANs with their IDs, names, and descriptions"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "network-audit@company.com",
      "correlation_id": "q4-vlan-audit-2024"
    },
    "tool": "phpipam.vlans.list",
    "args": {
      "show_all_fields": false
    }
  }' | jq
```

### Arguments

- **show_all_fields** (optional): Include all available fields
  - `false` (default): Essential fields (vlanId, domainId, name, number, description)
  - `true`: Complete VLAN data including editDate and custom fields

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "Found 25 VLANs:\n{'vlanId': '1', 'domainId': '1', 'name': 'Management', 'number': 10, 'description': 'Management VLAN'}\n{'vlanId': '2', 'domainId': '1', 'name': 'Production', 'number': 100, 'description': 'Production servers'}\n{'vlanId': '3', 'domainId': '1', 'name': 'Development', 'number': 200, 'description': 'Dev environment'}"
  },
  "meta": {
    "tool": "phpipam.vlans.list"
  }
}
```

### Response Fields

- **vlanId**: VLAN record identifier in phpIPAM
- **domainId**: L2 domain assignment
- **name**: VLAN name/label
- **number**: VLAN ID (1-4094)
- **description**: VLAN purpose/description

## VLAN Audit Workflow

### 1. List All VLANs
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.vlans.list", "args": {}}' | jq
```

### 2. Check Subnets in VLAN
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.vlans.get_subnets", "args": {"vlan_id": "2"}}' | jq
```

### 3. Review L2 Domains
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.vlans.domains.list", "args": {}}' | jq
```

### 4. Get VLANs by Domain
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.vlans.domains.get_vlans", "args": {"domain_id": "1"}}' | jq
```

## Audit Checklist

- [ ] All VLANs have descriptive names
- [ ] VLAN numbers follow organization standards
- [ ] No duplicate VLAN numbers in same domain
- [ ] All VLANs assigned to correct L2 domain
- [ ] Descriptions accurately reflect usage
- [ ] Unused VLANs identified for reclamation
- [ ] VLAN-to-subnet mappings verified

## Common VLAN Patterns

### Standard Enterprise VLANs
- VLAN 1: Native/Default
- VLAN 10: Management
- VLAN 100-199: Production
- VLAN 200-299: Development
- VLAN 300-399: Testing
- VLAN 900-999: Guest/Public

## Tips

- **Use consistent naming** conventions
- **Document purpose** in descriptions
- **Group by L2 domains** for multi-site deployments
- **Reserve VLAN ranges** for different purposes
- **Review regularly** for orphaned VLANs
- **Track changes** with editDate field

## Related Examples

- [07 - Subnet Management](07_subnet_management.md)
- [01 - List Sections](01_list_sections.md)
