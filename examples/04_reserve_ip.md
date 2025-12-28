# phpipam.addresses.create - Reserve IP Address

## Purpose

Reserve or allocate IP address with associated metadata (hostname, description, MAC, owner). Supports both manual IP specification and automatic assignment from available pool.

## When to Use

- Reserving static IP for new server or device
- Pre-allocating IPs for planned deployments
- Documenting IP assignments with ownership
- Assigning IPs to virtual services (VIPs, load balancers)
- Creating IP reservations for DNS entries

## Use Case

**Scenario**: DevOps team is deploying new web server and needs to reserve IP 10.0.1.50 with hostname "web-server-05", MAC address, and team ownership before server provisioning.

**User Prompt**: "Reserve IP 10.0.1.50 in subnet 42 with hostname web-server-05 for production web server owned by DevOps team"

## Request

### Manual IP Assignment

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "devops@company.com",
      "correlation_id": "web-server-deployment-2024"
    },
    "tool": "phpipam.addresses.create",
    "args": {
      "subnet_id": "42",
      "ip": "10.0.1.50",
      "hostname": "web-server-05",
      "description": "Production web server",
      "mac": "00:50:56:12:34:5A",
      "owner": "DevOps Team"
    }
  }' | jq
```

### Auto-assign IP (Recommended)

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.addresses.create",
    "args": {
      "subnet_id": "42",
      "hostname": "app-server-03",
      "description": "Application server",
      "owner": "Development Team"
    }
  }' | jq
```
*Omit `ip` parameter for automatic assignment of next available IP*

### Arguments

- **subnet_id** (required): Target subnet identifier
- **ip** (optional): Specific IP address to reserve
  - If omitted, automatically assigns next free IP
  - Format: "192.168.1.100"
- **hostname** (optional): Device hostname
  - Format: lowercase, hyphens allowed
- **description** (optional): Purpose or role description
  - Max 255 characters
- **mac** (optional): MAC address
  - Format: "00:50:56:12:34:56" or "00-50-56-12-34-56"
- **owner** (optional): Responsible team or person
  - For accountability and contact purposes

## Expected Response

### Success
```json
{
  "status": "ok",
  "data": {
    "result": "✅ IP address reserved: 10.0.1.50 (ID: 1523)"
  },
  "meta": {
    "tool": "phpipam.addresses.create"
  }
}
```

### Error - IP Already Exists
```json
{
  "status": "error",
  "error": {
    "code": "api_error",
    "message": "Address already exists"
  },
  "meta": {
    "tool": "phpipam.addresses.create"
  }
}
```

## Pre-reservation Validation

### Check IP Availability
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.search", "args": {"search_term": "10.0.1.50"}}' | jq
```

### Find Next Free IP
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_first_free", "args": {"subnet_id": "42"}}' | jq
```

### Check Subnet Capacity
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.subnets.get_usage", "args": {"subnet_id": "42"}}' | jq
```

## Follow-up Actions

### Verify Reservation
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.get", "args": {"address_id": "1523"}}' | jq
```

### Update After Deployment
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.addresses.update",
    "args": {
      "address_id": "1523",
      "mac": "00:50:56:12:34:5B",
      "description": "Production web server - Updated post-deployment"
    }
  }' | jq
```

## Reservation Workflows

### Static Server
1. Find subnet capacity
2. Reserve specific IP
3. Document hostname, MAC, owner
4. Deploy server with IP
5. Verify connectivity

### Auto-assigned
1. Check subnet has capacity
2. Create reservation without IP
3. Retrieve assigned IP
4. Configure device
5. Update MAC after deployment

### Bulk Reservations
For cluster deployments, repeat create for each node with sequential hostnames.

## Tips

- **Use auto-assign** for dynamic environments to avoid conflicts
- **Reserve static IPs** for critical infrastructure (gateways, DNS, etc.)
- **Include MAC addresses** for easier device tracking
- **Set ownership** for accountability
- **Use descriptive hostnames** following naming conventions
- **Check capacity first** before bulk reservations
- **Document purpose** in description field
- **Validate after creation** to confirm assignment

## Common Patterns

### Production Server
```json
{
  "subnet_id": "42",
  "ip": "10.0.1.50",
  "hostname": "prod-web-01",
  "description": "Production web server - Apache",
  "owner": "Web Operations Team"
}
```

### Network Equipment
```json
{
  "subnet_id": "10",
  "ip": "192.168.1.1",
  "hostname": "core-switch-01",
  "description": "Core network switch",
  "mac": "00:1A:2B:3C:4D:5E",
  "owner": "Network Team"
}
```

### Virtual IP (VIP)
```json
{
  "subnet_id": "42",
  "ip": "10.0.1.100",
  "hostname": "vip-web-cluster",
  "description": "Load balancer VIP for web cluster",
  "owner": "Infrastructure Team"
}
```

## Related Examples

- [05 - Find Free IP](05_find_free_ip.md)
- [06 - Update IP Information](06_update_ip.md)
- [02 - Search Addresses](02_search_addresses.md)
- [03 - Subnet Usage](03_subnet_usage.md)
