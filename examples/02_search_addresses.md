# phpipam.addresses.search - Search IP Addresses

## Purpose

Search for IP addresses using IP address, hostname, or partial matches. Essential for quickly locating network resources and verifying IP allocations before changes.

## When to Use

- Finding information about specific IP address
- Locating devices by hostname
- Discovering all IPs in subnet range
- Troubleshooting network connectivity issues
- Validating IP assignments before allocation

## Use Case

**Scenario**: Network administrator receives complaint about slow network from IP 10.0.1.157 and needs to identify device, owner, and associated services.

**User Prompt**: "Find all information about IP address 10.0.1.157"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "network-ops@company.com",
      "correlation_id": "troubleshoot-slow-network"
    },
    "tool": "phpipam.addresses.search",
    "args": {
      "search_term": "10.0.1.157"
    }
  }' | jq
```

### Arguments

- **search_term** (required): Search query
  - Full IP: `"192.168.1.100"`
  - Partial IP: `"192.168.1"` (finds all in range)
  - Hostname: `"web-server-01"`
  - Partial hostname: `"web-"` (finds all matching)
  - Network prefix: `"10.0"` (finds all 10.0.x.x)

## Expected Response

```json
{
  "status": "ok",
  "data": {
    "result": "Found 1 addresses matching '10.0.1.157':\n{'id': '1523', 'subnetId': '42', 'ip': '10.0.1.157', 'hostname': 'web-server-05', 'description': 'Production web server', 'mac': '00:50:56:12:34:5A', 'owner': 'IT Operations Team'}"
  },
  "meta": {
    "tool": "phpipam.addresses.search"
  }
}
```

### Response Fields

- **id**: Address record ID (for updates/deletes)
- **subnetId**: Parent subnet identifier
- **ip**: IP address
- **hostname**: Device hostname
- **description**: Address description/purpose
- **mac**: MAC address
- **owner**: Responsible team/person
- **tag**: Status tag (Used, Reserved, Offline, etc.)
- **deviceId**: Associated device ID
- **location**: Physical location ID
- **lastSeen**: Last seen timestamp

## Search Patterns

### Exact IP
```json
{"tool": "phpipam.addresses.search", "args": {"search_term": "192.168.1.100"}}
```

### Subnet Range
```json
{"tool": "phpipam.addresses.search", "args": {"search_term": "192.168.1"}}
```

### Hostname
```json
{"tool": "phpipam.addresses.search", "args": {"search_term": "web-server"}}
```

### MAC Address Search (use dedicated tool)
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.search_mac", "args": {"mac_address": "00:50:56"}}' | jq
```

## Follow-up Actions

### Get Complete Details
```json
{"tool": "phpipam.addresses.get", "args": {"address_id": "1523"}}
```

### Ping Address
```json
{"tool": "phpipam.addresses.ping", "args": {"address_id": "1523"}}
```

### Check Subnet
```json
{"tool": "phpipam.subnets.get", "args": {"subnet_id": "42", "with_usage": true}}
```

## Tips

- Use partial searches for broader results
- Search is case-insensitive for hostnames
- No results returns "No addresses found..." message
- MAC searches support vendor OUI prefix lookup
- Combine searches to narrow results

## Related Examples

- [04 - Reserve IP Address](04_reserve_ip.md)
- [05 - Find Free IP](05_find_free_ip.md)
- [06 - Update IP Information](06_update_ip.md)
