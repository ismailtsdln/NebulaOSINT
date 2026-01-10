# NebulaOSINT Project Structure

## 📁 Directory Layout

```
NebulaOSINT/
├── nebula/                    # Main package
│   ├── __init__.py           # Package initialization with exports
│   ├── cli/                  # Command-line interface
│   │   ├── __init__.py
│   │   └── main.py          # CLI entry point (improved)
│   ├── core/                 # Core functionality
│   │   ├── __init__.py
│   │   ├── engine.py        # Search engine (improved)
│   │   ├── permutation.py   # Username variations (enhanced)
│   │   └── sites.py         # Site management (improved)
│   ├── network/              # Network layer
│   │   ├── __init__.py
│   │   └── requester.py     # HTTP requests (improved)
│   ├── outputs/              # Export handlers
│   │   ├── __init__.py
│   │   └── reporter.py      # Report generation (enhanced)
│   └── plugins/              # Plugin system (future)
│       └── __init__.py
├── data/                      # Data files
│   └── sites.json            # Platform database (223 sites)
├── docs/                      # Documentation
│   ├── README.md             # Documentation index
│   ├── QUICKSTART.md         # Quick start guide
│   ├── EXAMPLES.md           # Usage examples
│   ├── DATABASE.md           # Database documentation
│   ├── CHANGELOG.md          # Version history
│   ├── IMPROVEMENTS.md       # Enhancement details
│   └── SUMMARY.md            # Project overview
├── tests/                     # Test suite
│   ├── __init__.py
│   └── test_core.py          # Core module tests (improved)
├── scripts/                   # Utility scripts
│   └── generate_sites.py     # Site generator helper
├── .gitattributes            # Git attributes
├── README.md                 # Main documentation
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project metadata
└── PROJECT_STRUCTURE.md      # This file
```

## 🎯 Key Improvements

### Code Quality
- ✅ Modern Python 3.10+ type hints
- ✅ Comprehensive docstrings
- ✅ Better error handling
- ✅ Async/await patterns
- ✅ Clean code structure

### Documentation
- ✅ Organized in `/docs` directory
- ✅ Clear structure and navigation
- ✅ Comprehensive guides
- ✅ Usage examples

### Testing
- ✅ pytest-based test suite
- ✅ Comprehensive test coverage
- ✅ Integration tests
- ✅ Fixture-based testing

### Project Organization
- ✅ Logical directory structure
- ✅ Separated concerns
- ✅ Clear module boundaries
- ✅ Proper package structure

## 📊 Module Overview

### nebula.core
Core functionality including search engine, site management, and permutation logic.

**Key Classes:**
- `SearchEngine`: Orchestrates async searches
- `SiteManager`: Manages platform database
- `PermutationEngine`: Generates username variations

### nebula.network
Network layer for HTTP requests.

**Key Classes:**
- `NetworkManager`: Async HTTP client with proxy support

### nebula.outputs
Result export and reporting.

**Key Classes:**
- `Reporter`: Multi-format report generation (CSV, JSON, HTML)

### nebula.cli
Command-line interface.

**Key Modules:**
- `main.py`: CLI entry point with rich output

## 🔧 Development

### Running Tests
```bash
pytest tests/ -v
pytest tests/ --cov=nebula
```

### Type Checking
```bash
mypy nebula/
```

### Code Formatting
```bash
black nebula/
isort nebula/
```

## 📦 Package Structure

### Exports
The main `nebula/__init__.py` exports key classes:
- SearchEngine
- SiteManager
- NetworkManager
- PermutationEngine
- Reporter

### Version
Current version: 1.0.0

## 🎨 Code Style

- **Type Hints**: Python 3.10+ union syntax (str | None)
- **Docstrings**: Google style
- **Line Length**: 88 characters (Black default)
- **Imports**: Sorted with isort

## 📝 Documentation Structure

### docs/README.md
Documentation index and navigation

### docs/QUICKSTART.md
5-minute quick start guide

### docs/EXAMPLES.md
Real-world usage scenarios

### docs/DATABASE.md
Platform database documentation

### docs/CHANGELOG.md
Version history and changes

### docs/IMPROVEMENTS.md
Detailed enhancement breakdown

### docs/SUMMARY.md
High-level project overview

## 🚀 Getting Started

1. **Installation**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Tests**
   ```bash
   pytest tests/ -v
   ```

3. **Use CLI**
   ```bash
   python -m nebula.cli.main username
   ```

4. **Import as Library**
   ```python
   from nebula import SearchEngine, SiteManager, NetworkManager
   ```

## 📊 Statistics

- **Total Lines of Code**: ~2000
- **Total Platforms**: 223
- **Total Categories**: 22
- **Test Coverage**: High
- **Documentation Pages**: 7

## 🔄 Maintenance

### Adding New Platforms
Edit `data/sites.json` or use `scripts/generate_sites.py`

### Updating Documentation
Edit files in `docs/` directory

### Running Tests
Use pytest for all test execution

---

**NebulaOSINT** v1.0.0 - Advanced User Reconnaissance Tool
