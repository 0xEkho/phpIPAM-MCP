# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-28

### Added

#### Core Features
- **Complete phpIPAM API Integration**: Full REST API support with token-based authentication
- **63 MCP Tools**: Comprehensive coverage across all phpIPAM modules
- **10 API Modules**: 
  - Sections (list, get, search with custom fields support)
  - Subnets (list, get, search, usage stats, custom fields)
  - Addresses (list, get, search, ping status, tags, custom fields)
  - VLANs (list, get, search by domain/number, custom fields)
  - VRFs (list, get, search with custom fields)
  - L2 Domains (list, get, search with custom fields)
  - Devices (list, get, search with inventory details)
  - Locations (list, get with hierarchy support)
  - Nameservers (list, get nameserver configurations)
  - Tools (prefix search, IP location, subnet calculations)

#### Advanced Capabilities
- **Pagination Support**: All list operations support limit/offset parameters
- **Custom Fields**: Access to custom field data across all applicable modules
- **Search Capabilities**: Global search, MAC address lookup, hostname search, IP search
- **Field Filtering**: Optional `all_fields` parameter for detailed or minimal responses
- **Filtering Options**: Search by tags, state (online/offline), custom attributes

#### Infrastructure
- **Docker Support**: Multi-stage Dockerfile with health checks and docker-compose setup
- **Configuration Management**: Environment-based configuration with YAML support
- **Async Operations**: FastAPI-based async HTTP server for optimal performance
- **Error Handling**: Comprehensive error handling with detailed logging
- **MCP Compliance**: Full Model Context Protocol specification support

#### Documentation
- **8 Detailed Examples**: Complete usage guides with real-world scenarios
- **API Reference**: Comprehensive tool documentation
- **Deployment Guide**: Docker and development setup instructions
- **Contributing Guidelines**: Development workflow and standards

