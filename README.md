# OpenStem Agent

A Python project for OpenStem Agent.

## Installation

```bash
pip install -e .
```

## Development

Install development dependencies:

```bash
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Project Structure

- `openstem/` - Main package
  - `core/` - Core functionality
  - `github/` - GitHub integration
  - `ranking/` - Ranking module
  - `search/` - Search module
  - `utils/` - Utility functions
- `tests/` - Test suite
- `docs/` - Documentation
- `examples/` - Example scripts
- `scripts/` - Utility scripts


## Current Direction
This project is a foundation for an AI-powered research assistant that could eventually integrate an LLM, retrieve data from multiple sources, and answer user questions conversationally. 

## License

MIT
