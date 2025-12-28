# phpipam.subnets.get_first_free - Find Free IP Address

## Purpose

Quickly locate the first available (unassigned) IP address in a subnet. Essential for efficient IP allocation and avoiding conflicts during manual assignments.

## When to Use

- Before reserving IP addresses manually
- Planning network expansions
- Finding available IPs in near-full subnets
- Automating IP allocation workflows
- Validating subnet has capacity before deployments

## Use Case

**Scenario**: System administrator needs to deploy three new database servers and wants to find next available IPs in production subnet to reserve them sequentially.

**User Prompt**: "What is the next available IP address in subnet 42?"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "sysadmin@company.com",
      "correlation_id": "db-server-deployment"
    },
    "tool": "phpipam.subnets.get_first_free",
    "args": {
      "subnet_id": "42"
    }
  }' | jq
```

### Arguments

- **subnet_id** (required): Subnet identifier
  - Obtain from `phpipam.subnets.list` or `phpipam.sections.get_subnets`
  - Must be valid existing subnet with available IPs

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "First free IP: 10.0.1.157"
  },
  "meta": {
    "tool": "phpipam.subnets.get_first_free"
  }
}
```

### No Free IPs Available

```json
{
  "status": "ok",
  "data": {
    "result": "No free IP addresses available in subnet"
  }
}
```

## Complete Workflow

### 1. Find Free IP

```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_first_free", "args": {"subnet_id": "42"}}' | jq
```

### 2. Reserve Found IP

```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.addresses.create",
    "args": {
      "subnet_id": "42",
      "ip": "10.0.1.157",
      "hostname": "db-server-01",
      "description": "Primary database server",
      "owner": "Database Team"
    }
  }' | jq
```

### 3. Verify Reservation

```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.search", "args": {"search_term": "10.0.1.157"}}' | jq
```

## Tips

- **Check capacity first** using `phpipam.subnets.get_usage`
- **Reserve immediately** after finding to avoid race conditions
- **Use auto-assign** instead if possible (via `phpipam.addresses.create` without IP parameter)
- **Sequential allocation** may leave gaps if IPs were deleted
- **Gateway/broadcast IPs** are automatically excluded
- **Reserved ranges** (DHCP pools) may not show as occupied

## Related Examples

- [04 - Reserve IP Address](04_reserve_ip.md)
- [03 - Subnet Usage](03_subnet_usage.md)
