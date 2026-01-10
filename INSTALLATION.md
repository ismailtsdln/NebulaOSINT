# NebulaOSINT Installation Guide 📦

## Quick Installation

### Method 1: Development Mode (Recommended)

This enables the short `nebula` command:

```bash
# Clone the repository
git clone https://github.com/ismailtsdln/NebulaOSINT.git
cd NebulaOSINT

# Install in editable/development mode
pip install -e .
```

After this, you can use:
```bash
nebula username
```

### Method 2: Regular Installation

```bash
# Clone the repository
git clone https://github.com/ismailtsdln/NebulaOSINT.git
cd NebulaOSINT

# Install dependencies only
pip install -r requirements.txt
```

After this, you must use the longer command:
```bash
python -m nebula.cli.main username
```

---

## Verification

Test your installation:

```bash
# If installed with pip install -e .
nebula --help

# Or if using requirements.txt only
python -m nebula.cli.main --help
```

You should see the help message with all available options.

---

## Requirements

- **Python 3.10+**
- **pip** (Python package manager)
- Internet connection

### Dependencies

All dependencies are automatically installed:
- `httpx>=0.24.0` - Async HTTP client
- `rich>=13.4.0` - Beautiful terminal output
- `click>=8.1.0` - CLI framework
- `pandas>=2.0.0` - Data export (CSV/Excel)
- `openpyxl>=3.1.2` - Excel support

---

## Usage Examples

### Using Short Command (after `pip install -e .`)

```bash
# Basic search
nebula johndoe

# With fuzzy search
nebula johndoe --fuzzy

# Export to CSV
nebula johndoe --csv results.csv

# Export to HTML report
nebula johndoe --html report.html

# Full example with all options
nebula johndoe --fuzzy --timeout 20 --csv out.csv --html report.html
```

### Using Module Command (works always)

```bash
# Basic search
python -m nebula.cli.main johndoe

# With options
python -m nebula.cli.main johndoe --fuzzy --csv results.csv
```

---

## Troubleshooting

### Command not found: nebula

If you get "command not found: nebula", it means:
1. You didn't install with `pip install -e .`, OR
2. Your Python scripts directory is not in PATH

**Solution 1:** Install with `pip install -e .`
```bash
pip install -e .
```

**Solution 2:** Use the full command
```bash
python -m nebula.cli.main username
```

### Import errors

If you get import errors, make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Permission errors

On Linux/Mac, you might need:
```bash
pip install -e . --user
```

Or use a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e .
```

---

## Virtual Environment (Recommended)

For a clean installation:

```bash
# Create virtual environment
python3 -m venv nebula-env

# Activate it
source nebula-env/bin/activate  # Linux/Mac
# OR
nebula-env\Scripts\activate  # Windows

# Install NebulaOSINT
cd NebulaOSINT
pip install -e .

# Now you can use
nebula username
```

---

## Uninstallation

```bash
pip uninstall nebula-osint
```

---

## Updating

```bash
cd NebulaOSINT
git pull
pip install -e . --upgrade
```

---

## Platform Support

- ✅ Linux
- ✅ macOS
- ✅ Windows
- ✅ WSL (Windows Subsystem for Linux)

---

**Need Help?** 
- Check the [README](README.md)
- Review [documentation](docs/)
- Open an [issue](https://github.com/ismailtsdln/NebulaOSINT/issues)

🌌 Happy Installing!
