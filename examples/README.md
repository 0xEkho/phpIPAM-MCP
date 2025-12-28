# phpIPAM MCP Server - Usage Examples

Practical examples demonstrating phpIPAM MCP Server tools for common network management tasks.

## Available Examples

| # | Example | Description |
|---|---------|-------------|
| 01 | [List Sections](01_list_sections.md) | Browse network organization structure |
| 02 | [Search IP Addresses](02_search_addresses.md) | Find IPs by address, hostname, or MAC |
| 03 | [Subnet Usage Statistics](03_subnet_usage.md) | Check subnet capacity and utilization |
| 04 | [Reserve IP Address](04_reserve_ip.md) | Allocate static IP addresses |
| 05 | [Find Free IP](05_find_free_ip.md) | Locate available IPs in subnet |
| 06 | [Update IP Information](06_update_ip.md) | Modify IP address records |
| 07 | [Subnet Management](07_subnet_management.md) | Create and manage subnets |
| 08 | [VLAN Audit](08_vlan_audit.md) | Review VLAN configuration |
| 09 | [Device Inventory](09_device_inventory.md) | Track network equipment |
| 10 | [Location Management](10_location_management.md) | Manage physical locations |

## Example Format

Each example follows this structure:

- **Purpose** - What the tool accomplishes
- **When to Use** - Common scenarios and use cases
- **Use Case** - Real-world scenario with user prompt
- **Request** - Complete curl command with JSON payload
- **Arguments** - Parameter descriptions and options
- **Expected Response** - Sample JSON output
- **Follow-up Actions** - Related operations
- **Tips** - Best practices and common pitfalls

## Getting Started

### Prerequisites

1. phpIPAM MCP Server running:
   ```bash
   cd deploy && docker-compose up -d
   ```

2. Verify server health:
   ```bash
   curl http://localhost:8081/healthz
   ```

3. Valid credentials configured in `.env`

### Testing Examples

Execute examples using curl:

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.sections.list",
    "args": {}
  }' | jq
```

### With MCP Clients

Use natural language with Claude Desktop or compatible clients:

> "List all IP sections in phpIPAM"

## Common Workflows

### New Server Deployment
1. [Find Free IP](05_find_free_ip.md) → Locate available address
2. [Reserve IP](04_reserve_ip.md) → Allocate to new server
3. [Update IP](06_update_ip.md) → Add MAC and details

### Network Audit
1. [List Sections](01_list_sections.md) → Review organization
2. [Subnet Usage](03_subnet_usage.md) → Check capacity
3. [VLAN Audit](08_vlan_audit.md) → Verify configuration

### Troubleshooting
1. [Search Addresses](02_search_addresses.md) → Find by IP/hostname
2. [Device Inventory](09_device_inventory.md) → Check device info
3. [Subnet Management](07_subnet_management.md) → Review network details

## Support

- **Documentation**: [Main README](../README.md)
- **Deployment**: [Deploy Guide](../deploy/README.md)
- **Issues**: [GitHub Issues](https://github.com/rpoulard/phpIPAM-MCP/issues)
