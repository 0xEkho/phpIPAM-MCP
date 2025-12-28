# phpipam.subnets.get_usage - Subnet Usage Statistics

## Purpose

Retrieve detailed usage statistics for a subnet including used IPs, free IPs, and utilization percentages. Critical for capacity planning and identifying subnets nearing exhaustion.

## When to Use

- Monitoring subnet capacity and utilization
- Planning network expansions
- Identifying subnets needing additional space
- Generating capacity reports for management
- Troubleshooting IP exhaustion issues

## Use Case

**Scenario**: IT manager needs to prepare quarterly capacity report showing which subnets are running out of available IPs and may need expansion.

**User Prompt**: "Show me the usage statistics for subnet ID 42 including how many IPs are used and available"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "capacity-planning@company.com",
      "correlation_id": "quarterly-subnet-review"
    },
    "tool": "phpipam.subnets.get_usage",
    "args": {
      "subnet_id": "42"
    }
  }' | jq
```

### Arguments

- **subnet_id** (required): Subnet identifier from phpIPAM
  - Obtain from `phpipam.subnets.list` or `phpipam.sections.get_subnets`
  - Must be valid existing subnet ID

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "{'Used': 156, 'maxhosts': 254, 'freehosts': 98, 'freehosts_percent': 38.6, 'Used_percent': 61.4, 'match': true}"
  },
  "meta": {
    "tool": "phpipam.subnets.get_usage"
  }
}
```

### Response Fields

- **Used**: Number of IP addresses currently allocated
- **maxhosts**: Maximum number of usable host addresses (network size minus network/broadcast)
- **freehosts**: Number of available IP addresses
- **freehosts_percent**: Percentage of free addresses (free/max * 100)
- **Used_percent**: Percentage of used addresses (used/max * 100)
- **match**: Validation flag indicating calculation accuracy

### Calculation Examples

For a /24 subnet (192.168.1.0/24):
- **maxhosts**: 254 (256 - 2 for network/broadcast)
- **Used**: 156 addresses assigned
- **freehosts**: 98 (254 - 156)
- **Used_percent**: 61.4% (156/254 * 100)
- **freehosts_percent**: 38.6% (98/254 * 100)

## Alternative: Get Subnet with Usage

To get subnet details and usage in single call:

```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.subnets.get",
    "args": {
      "subnet_id": "42",
      "with_usage": true
    }
  }' | jq
```

This returns subnet info (CIDR, description, VLAN) plus usage statistics.

## Follow-up Actions

### List All Addresses
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_addresses", "args": {"subnet_id": "42"}}' | jq
```

### Find Next Free IP
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_first_free", "args": {"subnet_id": "42"}}' | jq
```

### Get Child Subnets
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_slaves", "args": {"subnet_id": "42", "recursive": true}}' | jq
```

## Capacity Planning Guidelines

| Used % | Status | Action Required |
|--------|--------|----------------|
| 0-50% | Healthy | Monitor regularly |
| 50-75% | Moderate | Review growth trends |
| 75-90% | Warning | Plan expansion |
| 90-95% | Critical | Immediate action needed |
| 95-100% | Exhausted | Emergency expansion or reclamation |

## Tips

- **Monitor regularly**: Check high-utilization subnets monthly
- **Set alerts**: Configure monitoring at 80% threshold
- **Plan ahead**: Expand before reaching 90% utilization
- **Review allocations**: Audit for unused/stale IPs
- **Consider segmentation**: Split large subnets if needed
- **Document changes**: Track capacity changes over time

## Common Use Cases

### Quarterly Capacity Review
Generate reports showing utilization across all critical subnets to identify growth trends.

### Pre-deployment Planning
Check available capacity before deploying new services or expanding infrastructure.

### Subnet Optimization
Identify over-provisioned subnets that can be reclaimed or consolidated.

### Alert Threshold Monitoring
Set up automated checks to alert when subnets exceed capacity thresholds.

## Related Examples

- [07 - Subnet Management](07_subnet_management.md)
- [05 - Find Free IP](05_find_free_ip.md)
- [04 - Reserve IP Address](04_reserve_ip.md)
