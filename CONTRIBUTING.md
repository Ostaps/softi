# Contributing to softi

## Development Setup

```bash
git clone <repo-url>
cd softi
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e ".[dev]"
```

## Running Locally

```bash
softi --help     # Run CLI
pytest           # Run tests
```

## Code Style

- Python 3.10+
- Ruff for linting and formatting
- MyPy for type checking
- Run `ruff check .` and `ruff format .` before committing

## Pull Requests

1. Fork the repo
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit PR

## Issues

Use GitHub Issues for bug reports and feature requests.
