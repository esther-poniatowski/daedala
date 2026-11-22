# Configuration

Users cannot configure the initialized scaffold at runtime. Files under the directory `config/` govern development tools only.

## Config Directory

The `config/` directory holds tool and linter configurations, not application
settings.

### `config/tools/`

External tool settings, each in its native format:

| File | Tool |
| ---- | ---- |
| `black.toml` | Black (formatter) |
| `mypy.ini` | Mypy (type checker) |
| `pylintrc.ini` | Pylint (linter, production code) |
| `pylintrc_tests.ini` | Pylint (linter, test code) |
| `pyrightconfig.json` | Pyright (type checker) |
| `releaserc.toml` | Semantic Release |

### `config/dictionaries/`

Word lists for the CSpell spell-checker extension:

| File | Scope |
| ---- | ----- |
| `project.txt` | Project-specific names and concepts. |
| `python.txt` | Python names (functions, modules) and programming concepts. |
| `tools.txt` | Tool-specific names and project management concepts. |
