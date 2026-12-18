<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="daedala"></a>

## daedala

<a id="daedala.info"></a>

### daedala.info()

Format diagnostic information on package and platform.

<a id="module-daedala.cli"></a>

<a id="command-line"></a>

## Command Line

Command-line interface for the daedala package.

Defines commands available via python -m daedala or daedala if installed as a script.

<a id="commands"></a>

### Commands

info : Display diagnostic information.

> **See also**
>
> `typer.Typer`
> : Library for building CLI applications: [https://typer.tiangolo.com/](https://typer.tiangolo.com/)

<a id="daedala.cli.cli_info"></a>

### daedala.cli.cli_info()

Display version and platform diagnostics.

<a id="daedala.cli.main_callback"></a>

### daedala.cli.main_callback(version=<typer.models.OptionInfo object>)

Root command for the package command-line interface.
