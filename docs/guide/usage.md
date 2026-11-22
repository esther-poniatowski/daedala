# Usage

## Command Line

The initial command-line interface reports package and platform diagnostics. After [installing from source](installation.md), the command below prints that information:

```sh
daedala info
```

## Application Programming Interface

Calling the function `daedala.info` returns the same diagnostics:

```python
import daedala

print(daedala.info())
```

## Next Steps

- [CLI Reference](cli-reference.md) -- Full command registry and options.
- [Development configuration](configuration.md) -- Configuration of the development tools.
- [API Reference](../api/index.md) -- Python API documentation.
