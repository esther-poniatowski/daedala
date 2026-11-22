# Daedala

![Maintenance](https://img.shields.io/maintenance/yes/2026)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue)](https://www.python.org/)
[![License: GPL](https://img.shields.io/badge/License-GPL--3.0-yellow.svg)](https://opensource.org/licenses/GPL-3.0)

Daedala provides a method that helps designers keep frameworks coherent.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Acknowledgments](#acknowledgments)
- [License](#license)

## Overview

Daedala develops a method for designing coherent frameworks. A stratified conditional assurance-and-planning graph derives the methodological state required by each design situation. When a premise changes, the same records identify the affected warrants.

The [framework-design overview](docs/guide/framework-design-overview.md) presents the method as an eight-stage route for a first design run.

### Motivation

Complex frameworks can combine purposes, concepts, and local choices that cannot coexist. Daedala exposes these conflicts before the designer must reconstruct the framework.

---

## Features

- [x] **Project scaffold:** supplies initial Python code and the tools needed to develop it.
- [x] **Methodology baseline:** derives a preferred sufficient route from active obligations and preserves its assurance case through revision.

---

## Quick Start

After [installing Daedala from source](docs/guide/installation.md), either interface can report the initialized package state.

### CLI

The help output shows how to invoke the command-line interface:

```sh
daedala --help
```

### Application Programming Interface

Calling the function `daedala.info` reports the Daedala release number and active platform:

```python
import daedala

print(daedala.info())
```

---

## Documentation

The guides separate user operations from the project architecture:

| Guide | Content |
| ----- | ------- |
| [Framework design overview](docs/guide/framework-design-overview.md) | Eight-stage route from a design problem to a revisable baseline |
| [Worked framework-design tutorial](docs/guide/framework-design-tutorial.md) | Complete fictional example with evaluation and revision |
| [Installation](docs/guide/installation.md) | Current source-installation procedure |
| [Usage](docs/guide/usage.md) | Current command-line and Python diagnostics |
| [CLI Reference](docs/guide/cli-reference.md) | Current command and global options |
| [Configuration](docs/guide/configuration.md) | Development-tool settings |
| [Methodology](docs/methodology/_index.md) | Complete method for framework construction and revision |
| [Architecture](docs/internals/architecture.md) | Current scaffold boundaries and unresolved implementation choices |

---

## Contributing

The [contribution guidelines](CONTRIBUTING.md) describe the development workflow.

---

## Acknowledgments

### Authors

**Author**: @esther-poniatowski

For academic use, the GitHub "Cite this repository" feature generates citations in
various formats. The [citation metadata](CITATION.cff) file is also available.

### Third-Party Dependencies

- **[Typer](https://typer.tiangolo.com/)** -- Command-line interface.

---

## License

This project is licensed under the terms of the [GNU General Public License v3.0](LICENSE).
