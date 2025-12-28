# phpipam.addresses.update - Update IP Information

## Purpose

Modify existing IP address record metadata including hostname, description, MAC address, and owner. Essential for maintaining accurate IPAM documentation.

## When to Use

- Updating hostname after server rename
- Adding MAC address post-deployment
- Changing ownership during team transfers
- Correcting documentation errors
- Updating descriptions for clarity

## Use Case

**Scenario**: Server "web-server-05" was deployed and now needs MAC address added, description updated with service details, and owner changed to new team.

**User Prompt**: "Update IP address 10.0.1.157 to add MAC address 00:50:56:12:34:5B and change owner to Platform Engineering Team"

## Request

```bash
curl -s \
  -H "Content-Type: application/json" \
  -X POST "http://localhost:8081/v1/tools/call" \
  -d '{
    "context": {
      "subject": "platform-eng@company.com",
      "correlation_id": "post-deployment-update"
    },
    "tool": "phpipam.addresses.update",
    "args": {
      "address_id": "1523",
      "hostname": "web-server-05-prod",
      "description": "Production web server - Nginx reverse proxy",
      "mac": "00:50:56:12:34:5B",
      "owner": "Platform Engineering Team"
    }
  }' | jq
```

### Arguments

- **address_id** (required): IP address record identifier
  - Obtain from search results or previous operations
- **hostname** (optional): New hostname
- **description** (optional): New description
- **mac** (optional): New MAC address
- **owner** (optional): New owner/responsible party

*All optional fields - only include fields you want to update*

## Expected Response

### Success
```json
{
  "status": "ok",
  "data": {
    "result": "✅ Address update: completed"
  },
  "meta": {
    "tool": "phpipam.addresses.update"
  }
}
```

### Error - Address Not Found
```json
{
  "status": "error",
  "error": {
    "code": "api_error",
    "message": "Address does not exist"
  }
}
```

## Update Workflows

### Find Address ID
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.search", "args": {"search_term": "10.0.1.157"}}' | jq
```

### Verify Current Data
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.get", "args": {"address_id": "1523"}}' | jq
```

### Update Specific Fields
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{
    "tool": "phpipam.addresses.update",
    "args": {
      "address_id": "1523",
      "mac": "00:50:56:12:34:5B"
    }
  }' | jq
```

### Confirm Changes
```bash
curl -s -H "Content-Type: application/json" -X POST \
  "http://localhost:8081/v1/tools/call" \
  -d '{"tool": "phpipam.addresses.get", "args": {"address_id": "1523"}}' | jq
```

## Common Update Scenarios

### Add MAC Post-Deployment
```json
{
  "address_id": "1523",
  "mac": "00:50:56:AA:BB:CC"
}
```

### Change Hostname
```json
{
  "address_id": "1523",
  "hostname": "new-hostname-01"
}
```

### Update Documentation
```json
{
  "address_id": "1523",
  "description": "Updated service description with more details"
}
```

### Transfer Ownership
```json
{
  "address_id": "1523",
  "owner": "New Team Name"
}
```

## Tips

- **Find address ID first** using search
- **Update only changed fields** - no need to resend all data
- **Validate after update** to confirm changes
- **Document reasons** for significant changes
- **Use consistent naming** conventions
- **Keep MAC addresses current** for tracking

## Related Examples

- [02 - Search Addresses](02_search_addresses.md)
- [04 - Reserve IP Address](04_reserve_ip.md)
