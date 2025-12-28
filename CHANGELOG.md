# Changelog

All notable changes to the phpIPAM MCP Server will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-12-28

### 🎉 Major Release - Complete Rebuild

This release represents a complete rewrite and expansion of the phpIPAM MCP Server with comprehensive API coverage.

### Added

#### Core Infrastructure
- **10 API Modules**: Comprehensive module structure for all phpIPAM endpoints
  - Sections: Full section management
  - Subnets: Complete subnet operations including hierarchy
  - Addresses: IP address management with search capabilities
  - VLANs: VLAN and L2 domain management
  - VRFs: VRF instance management
  - Devices: Network device management
  - Locations: Physical location tracking with coordinates
  - Nameservers: DNS nameserver management
  - Prefixes: Prefix management
  - Tools: Utility functions (search, ping, etc.)

#### MCP Tools
- **63 Comprehensive Tools**: Complete API coverage
  - 6 Section tools
  - 11 Subnet tools
  - 11 Address tools
  - 10 VLAN tools
  - 7 VRF tools
  - 8 Device tools
  - 6 Location tools
  - 2 Nameserver tools
  - 2 Utility tools

#### Features
- **Advanced Search**: Global search, MAC lookup, hostname search
- **Usage Statistics**: Real-time subnet utilization tracking
- **Field Filtering**: Optional `show_all_fields` parameter for all list operations
- **Hierarchical Support**: Recursive subnet and section queries
- **First Free IP**: Automatic IP allocation support
- **Bulk Operations**: Subnet truncation for bulk IP deletion

#### Docker Support
- Multi-stage Docker build for optimized image size
- Docker Compose configuration for easy deployment
- Health checks and monitoring
- Non-root user for security
- Production-ready logging configuration

#### Documentation
- **Comprehensive README**: Complete usage guide with 63 tools documented
- **API Reference**: Detailed documentation for all 63 tools
- **Usage Examples**: Python examples for all major operations
- **Docker Guide**: Complete containerization guide

### Changed

- **Complete API Client Refactor**: Now includes all HTTP methods (GET, POST, PATCH, PUT, DELETE, OPTIONS)
- **Modular Architecture**: Organized into separate modules for maintainability
- **Enhanced Error Handling**: Structured error responses with proper error codes
- **Improved Response Formatting**: Consistent formatting across all tools
- **Better Type Hints**: Comprehensive type annotations throughout

### Technical Details

- **Language**: Python 3.11+
- **Framework**: FastAPI
- **MCP Version**: 1.0
- **API Coverage**: 100% of core phpIPAM endpoints
- **Code Quality**: Black formatted, type-checked with MyPy
- **Architecture**: Modular, extensible, production-ready

### Dependencies

- `mcp>=1.1.0`
- `requests>=2.32.0`
- `pydantic>=2.7`
- `pydantic-settings>=2.2`
- `fastapi>=0.110`
- `uvicorn[standard]>=0.24`

### Migration Guide

For users upgrading from v0.1.0:

1. **Tool Names Changed**: All tools now use dotted notation
   - Old: `list_sections` → New: `phpipam.sections.list`
   - Old: `search_addresses` → New: `phpipam.addresses.search`

2. **Parameters Standardized**: Consistent parameter naming
   - `section_id`, `subnet_id`, `address_id`, etc.
   - Optional parameters use `Optional[str]` type hints

3. **Response Format**: Structured responses with `status`, `data`, `error`, `meta`

4. **Environment Variables**: Same configuration, no changes needed

### Breaking Changes

- All tool names have been renamed to use hierarchical dotted notation
- Response format changed to structured JSON
- Some parameter names have been standardized

### Security

- Non-root Docker user
- SSL verification enabled by default
- Secure token-based authentication
- Environment variable configuration (no hardcoded secrets)

### Performance

- Multi-stage Docker builds for smaller images
- Efficient field filtering to reduce payload size
- Connection reuse in API client
- Optimized module loading

### Known Limitations

- Write operations (POST/PATCH/DELETE) require appropriate API permissions
- Some advanced phpIPAM features not yet implemented (circuits, racks, NAT)
- No bulk import/export yet

### Roadmap

See README.md for planned features and roadmap.

---

## [0.1.0] - 2024-12-27

### Initial Release

- Basic section, subnet, and address management
- 7 core tools
- FastAPI server
- Basic MCP integration
- Simple authentication

---

## Version Number Format

Version numbers follow Semantic Versioning (MAJOR.MINOR.PATCH):
- **MAJOR**: Incompatible API changes
- **MINOR**: Backwards-compatible functionality additions
- **PATCH**: Backwards-compatible bug fixes

