"""
Entry point for the `daedala` package, invoked as a module.

Usage
-----
To launch the command-line interface, execute::

    python -m daedala


See Also
--------
daedala.cli: Module implementing the application's command-line interface.
"""

from .cli import app

app()
