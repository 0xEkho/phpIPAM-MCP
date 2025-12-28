# Contributing to phpIPAM MCP Server

Thank you for your interest in contributing! This guide will help you get started.

## Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/phpIPAM-MCP.git
   cd phpIPAM-MCP
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e ".[dev]"
   ```

4. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your phpIPAM test instance credentials
   ```

## Code Style

- Follow PEP 8 guidelines
- Use Black for formatting: `black phpipam_server/`
- Use isort for imports: `isort phpipam_server/`
- Type hints are encouraged

## Testing

```bash
# Run tests
pytest tests/

# With coverage
pytest --cov=phpipam_server tests/
```

## Adding New Tools

1. Add the API method in the appropriate module (`phpipam_server/modules/`)
2. Define the tool in `phpipam_server/tool_definitions.py`
3. Add example documentation in `examples/`
4. Update `CHANGELOG.md`

## Pull Request Process

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes with clear commit messages
3. Add tests for new functionality
4. Update documentation as needed
5. Push and create a Pull Request

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

## Questions?

Open an issue for discussion or reach out to the maintainers.

Thank you for contributing! 🎉
